"""Validate strict JSON-compatible YAML, schema and cross-registry invariants."""
import argparse
import json
import re
from pathlib import Path
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
SCHEMAS = {"engines":"engine","skills":"skill","capabilities":"capability",
           "dependencies":"dependency","projects":"project"}

def load(root=ROOT):
    data = {}
    for key, schema_name in SCHEMAS.items():
        schema = json.loads((root / "schemas" / (schema_name + ".schema.json")).read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
        value = json.loads((root / "registry" / (key + ".yaml")).read_text(encoding="utf-8"))
        Draft202012Validator(schema).validate(value)
        data[key] = value
    return data

def invariants(data):
    for name, items in data.items():
        ids = [row["id"] for row in items]
        if len(set(ids)) != len(ids):
            raise ValueError("duplicate IDs: " + name)
    engines = {e["id"]: e for e in data["engines"]}
    urls = [e["url"].lower() for e in engines.values() if e["url"]]
    if len(set(urls)) != len(urls):
        raise ValueError("duplicate engine URLs")
    for e in engines.values():
        if e["status"] in {"evaluated","integrated","verified","production-ready"} and not (e["revision"] and e["revision"].strip() and e["evidence"] and e["evidence"].strip()):
            raise ValueError("advanced status requires revision and evidence: " + e["id"])
        if e["url"] is None and e["kind"] != "component":
            raise ValueError("missing upstream: " + e["id"])
        if (e["kind"] == "reference") != (e["status"] == "reference"):
            raise ValueError("reference status mismatch: " + e["id"])
    for c in data["capabilities"]:
        refs = [c["primary"], *c["related"]]
        if len(refs) != len(set(refs)) or any(x not in engines for x in refs):
            raise ValueError("invalid capability references: " + c["id"])
        if engines[c["primary"]]["kind"] == "reference":
            raise ValueError("reference cannot own capability: " + c["id"])
        if c["state"] == "verified-ownership" and engines[c["primary"]]["status"] not in {"verified","production-ready"}:
            raise ValueError("unverified capability owner: " + c["id"])
    stages = {s["id"]: s for s in data["dependencies"]}
    for s in stages.values():
        if any(e not in engines for e in s["engines"]):
            raise ValueError("unknown stage engine")
        if any(d not in stages for d in s["depends_on"]):
            raise ValueError("unknown stage dependency")
        if s["status"] == "verified" and any(stages[d]["status"] != "verified" for d in s["depends_on"]):
            raise ValueError("verified stage has unfinished prerequisite")
    visiting, done = set(), set()
    def visit(i):
        if i in visiting:
            raise ValueError("dependency cycle")
        if i in done:
            return
        visiting.add(i)
        for d in stages[i]["depends_on"]:
            visit(d)
        visiting.remove(i)
        done.add(i)
    for i in stages:
        visit(i)
    if sum(p["pilot"] for p in data["projects"]) != 1:
        raise ValueError("exactly one pilot required")

def check_docs(root, data):
    readme = (root / "README.md").read_text(encoding="utf-8")
    catalog = readme[readme.index("## 2."):readme.index("## 5.")]
    urls = set(re.findall(r"^\| \[[^\]]+\]\((https://github\.com/[^)]+)\) \|", catalog, re.M))
    actual = {e["url"] for e in data["engines"] if e["url"]}
    if urls != actual:
        raise ValueError("README/registry URL mismatch: " + str(sorted(urls ^ actual)))
    for path in [*root.glob("*.md"), *root.glob("docs/**/*.md"), *root.glob(".github/**/*.md")]:
        text = path.read_text(encoding="utf-8")
        if len(re.findall(r"^ *" + chr(96)*3, text, re.M)) % 2:
            raise ValueError("unbalanced Markdown fences: " + str(path))
        for link in re.findall(r"\]\(([^)#\s]+)(?:#[^)]*)?\)", text):
            if re.match(r"^[A-Za-z][A-Za-z0-9+.-]*:", link):
                continue
            target = (path.parent / link).resolve()
            if not target.is_relative_to(root.resolve()) or not target.exists():
                raise ValueError("broken local link: " + str(path) + " -> " + link)
        if re.search(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|https://[a-z0-9-]+\.trycloudflare\.com", text):
            raise ValueError("possible sensitive data: " + str(path))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    data = load(args.root)
    invariants(data)
    check_docs(args.root, data)
    print("Registry validated:", ", ".join(f"{k}={len(v)}" for k,v in data.items()))

if __name__ == "__main__":
    main()
