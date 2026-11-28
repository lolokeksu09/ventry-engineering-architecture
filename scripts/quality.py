"""Scoped public dashboard checks and direct pinned dependency advisory audit."""
import argparse
import base64
import hashlib
from html.parser import HTMLParser
import json
import os
from pathlib import Path
import re
from urllib.request import Request, build_opener
from urllib.error import URLError
from scripts.check_upstream import NoRedirect
from scripts.github_sync import now
from scripts.validate_registry import ROOT

CSP_BASE = "default-src 'none'; base-uri 'none'; object-src 'none'; connect-src 'none'; form-action 'none'; img-src data:; style-src 'unsafe-inline'; script-src "
OSV_ENDPOINT = "https://api.osv.dev/v1/querybatch"
PIN = re.compile(r"([A-Za-z0-9][A-Za-z0-9_.-]*)==([A-Za-z0-9][A-Za-z0-9_.+-]*)")
ADVISORY = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,100}")

class Boundary(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.scripts = []
        self.active = None
        self.csp = []
        self.errors = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if any(k.startswith("on") for k in a):
            self.errors.append("inline event handler")
        if tag in {"iframe","object","embed","form","base","link","img","audio","video","source","style"}:
            if tag != "style":
                self.errors.append("unexpected resource or interactive element: "+tag)
        if tag == "meta" and a.get("http-equiv","").lower()=="content-security-policy":
            self.csp.append(a.get("content",""))
        elif tag == "meta" and "http-equiv" in a:
            self.errors.append("unexpected http-equiv")
        if tag == "script":
            if "src" in a or a.get("type","") not in {"","application/json"}:
                self.errors.append("unexpected script source/type")
            self.active = [] if a.get("type")!="application/json" else None
        if tag == "a":
            href=a.get("href","")
            if not (href.startswith("#") or re.fullmatch(r"https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_./-]+)?",href)):
                self.errors.append("unexpected static link")
    def handle_data(self,data):
        if self.active is not None:
            self.active.append(data)
    def handle_endtag(self,tag):
        if tag=="script" and self.active is not None:
            self.scripts.append("".join(self.active))
            self.active=None

def parse_html(page):
    parser=Boundary()
    parser.feed(page)
    parser.close()
    return parser

def script_hash(source):
    return "'sha256-"+base64.b64encode(hashlib.sha256(source.encode("utf-8")).digest()).decode("ascii")+"'"

def seal_page(page):
    parser=parse_html(page)
    if parser.errors or parser.csp or len(parser.scripts)!=1:
        raise ValueError("unexpected dashboard HTML boundary: "+", ".join(parser.errors))
    policy=CSP_BASE+script_hash(parser.scripts[0])
    marker='<meta name="color-scheme"'
    if page.count(marker)!=1:
        raise ValueError("missing CSP insertion point")
    return page.replace(marker,'<meta http-equiv="Content-Security-Policy" content="'+policy+'">'+marker,1)

def verify_page(page):
    p=parse_html(page)
    return not p.errors and len(p.scripts)==1 and p.csp==[CSP_BASE+script_hash(p.scripts[0])]

def pinned(root=ROOT):
    result={}
    for filename in ("requirements-dev.txt","requirements-ui.txt"):
        for line in (root/filename).read_text(encoding="utf-8").splitlines():
            line=line.strip()
            if not line or line.startswith("#"):
                continue
            match=PIN.fullmatch(line)
            if not match:
                raise ValueError("unapproved dependency format")
            name,version=match.groups()
            key=re.sub(r"[-_.]+","-",name).lower()
            if key in result and result[key]!=version:
                raise ValueError("conflicting dependency pins")
            result[key]=version
    if not result:
        raise ValueError("empty dependency scope")
    return sorted(result.items())

def request_osv(queries):
    # No credentials or repository contents: only public PyPI package/version pairs.
    request=Request(OSV_ENDPOINT,data=json.dumps({"queries":queries}).encode("utf-8"),
                    headers={"Content-Type":"application/json","User-Agent":"ventry-public-quality"},method="POST")
    with build_opener(NoRedirect()).open(request,timeout=15) as response:
        payload=response.read(1_000_001)
    if len(payload)>1_000_000:
        raise ValueError("oversized advisory response")
    return json.loads(payload)

def audit_dependencies(pins, query=None):
    rows=[{"name":n,"version":v,"advisories":[],"state":"NOT RUN"} for n,v in pins]
    if query is None:
        return {"status":"NOT RUN","reason":"offline-check","packages":rows}
    try:
        queries=[{"package":{"ecosystem":"PyPI","name":n},"version":v} for n,v in pins]
        results=query(queries).get("results")
        if not isinstance(results,list) or len(results)!=len(rows):
            raise ValueError("invalid result count")
        for row,res in zip(rows,results):
            if not isinstance(res,dict) or res.get("next_page_token"):
                raise ValueError("incomplete advisory results")
            vulns=res.get("vulns",[])
            if not isinstance(vulns,list) or any(not isinstance(x,dict) or not isinstance(x.get("id"),str) or not ADVISORY.fullmatch(x["id"]) for x in vulns):
                raise ValueError("invalid advisory record")
            row["advisories"]=sorted({x["id"] for x in vulns})
            row["state"]="FAIL" if row["advisories"] else "PASS"
    except (ValueError,TypeError,AttributeError,URLError,TimeoutError,OSError):
        # Do not publish incomplete results as a clean audit.
        return {"status":"NOT RUN","reason":"incomplete-or-unavailable","packages":[{"name":n,"version":v,"advisories":[],"state":"NOT RUN"} for n,v in pins]}
    return {"status":"FAIL" if any(r["advisories"] for r in rows) else "PASS","reason":"osv-querybatch","packages":rows}

def report(live=False, root=ROOT):
    template=(root/"site"/"template.html").read_text(encoding="utf-8")
    page=seal_page(template.replace("__REGISTRY_DATA__","{}"))
    if not verify_page(page):
        raise ValueError("dashboard security boundary check failed")
    pins=pinned(root)
    return {"version":1,"checked_at":now(),"revision":os.environ.get("GITHUB_SHA","local"),
            "checks":[{"id":"html-boundary","status":"PASS","scope":"Static HTML resource and handler allowlist; executable inline script hash and CSP"},
                      {"id":"pinned-inputs","status":"PASS","scope":"Direct Python dependency pin format; not a lockfile or SBOM"}],
            "dependency_audit":audit_dependencies(pins,request_osv if live else None)}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path,required=True)
    parser.add_argument("--live",action="store_true")
    args=parser.parse_args()
    result=report(args.live)
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print("Quality checks:",[(x["id"],x["status"]) for x in result["checks"]])
    print("OSV direct dependency audit:",result["dependency_audit"]["status"],
          "packages:",len(result["dependency_audit"]["packages"]))

if __name__=="__main__":
    main()
