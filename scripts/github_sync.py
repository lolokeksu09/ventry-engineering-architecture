"""Collect bounded, public GitHub observations; never promote integration status."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlsplit
from urllib.request import Request, build_opener
from scripts.check_upstream import NoRedirect
from scripts.validate_registry import load, invariants

API = "https://api.github.com"
PUBLISHED = "https://lolokeksu09.github.io/ventry-engineering-architecture/github-snapshot.json"
REPO = re.compile(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+")
SHA = re.compile(r"[0-9a-f]{40}")
DATE = re.compile(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z")
LIMIT = 2_000_000
CI_EVENTS = {"push", "pull_request", "workflow_dispatch", "schedule", "release", "workflow_call"}
MAX_JOB_SECONDS = 7 * 24 * 3600
RUN_STATES = {"queued", "in_progress", "completed", "waiting", "requested", "pending"}
CONCLUSIONS = {"success", "failure", "cancelled", "skipped", "timed_out", "action_required", "neutral", "stale", "startup_failure"}

def repo_key(url):
    if not isinstance(url, str):
        return None
    u = urlsplit(url)
    parts = u.path.strip("/").split("/")
    key = "/".join(parts[:2]).lower()
    return key if u.scheme == "https" and u.netloc == "github.com" and REPO.fullmatch(key) and all(p not in {".", ".."} for p in parts) else None

def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def timestamp(value):
    return value if isinstance(value, str) and DATE.fullmatch(value) else None

def short(value):
    return value if isinstance(value, str) and 0 < len(value) <= 160 and not any(ord(c)<32 for c in value) else None

def sha(value):
    return value if isinstance(value, str) and SHA.fullmatch(value) else None

def number(value):
    return value if type(value) is int and 0 <= value <= 10**16 else None

def fetch_json(url, token=None):
    if not (url.startswith(API + "/repos/") or url == PUBLISHED):
        raise ValueError("unapproved request")
    headers = {"Accept":"application/vnd.github+json","User-Agent":"ventry-public-architecture"}
    if token and url.startswith(API + "/repos/"):
        headers["Authorization"] = "Bearer " + token
    try:
        with build_opener(NoRedirect()).open(Request(url, headers=headers), timeout=8) as response:
            raw = response.read(LIMIT+1)
        if len(raw) > LIMIT:
            return None, "oversize"
        return json.loads(raw), "ok"
    except HTTPError as exc:
        return None, "http-" + str(exc.code)
    except (URLError, TimeoutError, ValueError, OSError):
        return None, "unavailable"

def api_get(path, token=None):
    return fetch_json(API + "/repos/" + path, token)

def list_items(raw, pull=False):
    if not isinstance(raw, list):
        return []
    return [{"number":number(x["number"]), "updated_at":timestamp(x.get("updated_at"))}
            for x in raw if isinstance(x,dict) and number(x.get("number")) and (pull or "pull_request" not in x)][:5]

def runs_items(raw):
    rows = raw.get("workflow_runs", []) if isinstance(raw,dict) else []
    if not isinstance(rows,list):
        return []
    return [{"id":number(x["id"]), "head_sha":sha(x.get("head_sha")),
             "status":x.get("status") if x.get("status") in RUN_STATES else None,
             "conclusion":x.get("conclusion") if x.get("conclusion") in CONCLUSIONS else None,
             "updated_at":timestamp(x.get("updated_at")),
             "workflow_id":number(x.get("workflow_id")),
             "run_attempt":number(x.get("run_attempt")),
             "event":x.get("event") if isinstance(x.get("event"),str) and x["event"] in CI_EVENTS else None}
            for x in rows if isinstance(x,dict) and number(x.get("id"))][:5]

def epoch(value):
    if not timestamp(value):
        return None
    try:
        return int(datetime.strptime(value,"%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc).timestamp())
    except (ValueError, OverflowError):
        return None

def job_timing(raw, run_id, attempt):
    """Only complete, identity-matched attempt samples yield wall and runner seconds."""
    if not isinstance(raw,dict) or not isinstance(raw.get("jobs"),list):
        return None
    rows=raw["jobs"]
    if not 0 < len(rows) <= 100 or number(raw.get("total_count")) != len(rows):
        return None
    intervals=[]
    seen=set()
    for j in rows:
        if not isinstance(j,dict) or j.get("run_id")!=run_id or j.get("run_attempt")!=attempt or j.get("status")!="completed":
            return None
        jid=number(j.get("id"))
        if not jid or jid in seen:
            return None
        seen.add(jid)
        conclusion=j.get("conclusion")
        if not isinstance(conclusion,str) or conclusion not in CONCLUSIONS:
            return None
        if conclusion=="skipped":
            continue
        start,end=epoch(j.get("started_at")),epoch(j.get("completed_at"))
        if start is None or end is None or not 0 <= end-start <= MAX_JOB_SECONDS:
            return None
        intervals.append((start,end))
    if not intervals:
        return None
    wall=max(b for a,b in intervals)-min(a for a,b in intervals)
    if not 0 <= wall <= MAX_JOB_SECONDS:
        return None
    return {"wall_seconds":wall,"runner_seconds":sum(b-a for a,b in intervals),
            "active_jobs":len(intervals),"longest_job_seconds":max(b-a for a,b in intervals)}

def observe_timings(key, runs, get):
    # At most five additional requests per extended repository. Never fetch logs or artifacts.
    for run in runs:
        run["timing"]=None
        run["timing_result"]="not-completed"
        if run["status"]!="completed":
            continue
        if not run["id"] or not run["run_attempt"] or not run["workflow_id"]:
            run["timing_result"]="missing-identity"
            continue
        path=f"{key}/actions/runs/{run['id']}/attempts/{run['run_attempt']}/jobs?per_page=100"
        raw,result=get(path)
        timing=job_timing(raw,run["id"],run["run_attempt"]) if result=="ok" else None
        run["timing"]=timing
        run["timing_result"]="ok" if timing is not None else "incomplete" if result=="ok" else result

def observe(key, extended, get=api_get):
    """Only public identity-matched repositories may contribute metadata."""
    raw, result = get(key)
    row = {"repo":key,"availability":"unverified","metadata_result":result}
    if result != "ok" or not isinstance(raw,dict):
        return row
    if raw.get("private") is not False or str(raw.get("full_name","")).lower()!=key:
        return {"repo":key,"availability":"unverified","metadata_result":"not-public-or-mismatch"}
    row.update(availability="archived" if raw.get("archived") is True else "available",
               default_branch=short(raw.get("default_branch")), updated_at=timestamp(raw.get("updated_at")),
               pushed_at=timestamp(raw.get("pushed_at")), open_issues_and_prs=number(raw.get("open_issues_count")),
               license=short(raw.get("license",{}).get("spdx_id")) if isinstance(raw.get("license"),dict) else None)
    rel, result = get(key+"/releases/latest")
    row["release_result"] = result
    row["release"] = None
    if result=="ok" and isinstance(rel,dict):
        # No title, body, assets or author data. Link constructed from numeric public ID.
        row["release"] = {"id":number(rel.get("id")),"tag":short(rel.get("tag_name")),
                          "published_at":timestamp(rel.get("published_at"))}
    if extended:
        branch=row["default_branch"]
        row["head_sha"]=None
        if branch:
            head, result=get(key+"/commits/"+quote(branch,safe=""))
            row["head_result"]=result
            if result=="ok" and isinstance(head,dict):
                row["head_sha"]=sha(head.get("sha"))
            runs,result=get(key+"/actions/runs?per_page=5&branch="+quote(branch,safe=""))
            row["ci_result"]=result
            row["runs"]=runs_items(runs) if result=="ok" else []
            observe_timings(key,row["runs"],get)
        else:
            row.update(head_result="unavailable",ci_result="unavailable",runs=[])
        issues,result=get(key+"/issues?state=open&sort=updated&direction=desc&per_page=30")
        row["issues_result"]=result
        row["issues"]=list_items(issues) if result=="ok" else []
        prs,result=get(key+"/pulls?state=open&sort=updated&direction=desc&per_page=5")
        row["prs_result"]=result
        row["prs"]=list_items(prs,True) if result=="ok" else []
    return row

def targets(data):
    all_repos={repo_key(e.get("url")) for e in data["engines"]}
    extended={repo_key(e.get("url")) for e in data["engines"] if e["kind"]=="owned-repository"}
    extended|={repo_key(p.get("url")) for p in data["projects"]}
    all_repos|=extended
    return sorted(all_repos-{None}), extended-{None}

def history(previous, current):
    # Previous Pages file is untrusted: retain only bounded, numeric summary fields.
    keys=("total","available","archived","unverified")
    rows=previous.get("history",[]) if isinstance(previous,dict) else []
    valid={}
    for x in rows[-30:] if isinstance(rows,list) else []:
        if not isinstance(x,dict) or not timestamp(x.get("at")):
            continue
        if any(type(x.get(k)) is not int or not 0<=x[k]<=10000 for k in keys):
            continue
        if x["total"]!=x["available"]+x["archived"]+x["unverified"] or x["at"]>=current["at"]:
            continue
        valid[x["at"][:10]]={"at":x["at"],**{k:x[k] for k in keys}}
    valid[current["at"][:10]]=current
    return sorted(valid.values(),key=lambda x:x["at"])[-14:]

def collect(data, get=api_get, previous=None, at=None):
    keys, extended=targets(data)
    if len(keys)>200:
        raise ValueError("sync budget exceeded; review before increasing")
    with ThreadPoolExecutor(max_workers=4) as pool:
        rows=list(pool.map(lambda key:observe(key,key in extended,get),keys))
    summary={"at":at or now(),"total":len(rows)}
    for state in ("available","archived","unverified"):
        summary[state]=sum(r["availability"]==state for r in rows)
    return {"version":1,"collected_at":summary["at"],"summary":summary,
            "repos":{r["repo"]:r for r in rows},"history":history(previous,summary)}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path,required=True)
    args=parser.parse_args()
    data=load()
    invariants(data)
    token=os.environ.get("GITHUB_TOKEN")
    previous,_=fetch_json(PUBLISHED)
    result=collect(data,lambda path:api_get(path,token),previous)
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print("Public GitHub snapshot:",json.dumps(result["summary"]))
    print("Extended repository observations:",sum("ci_result" in r for r in result["repos"].values()))
    print("History days:",len(result["history"]))

if __name__=="__main__":
    main()
