"""Generate a self-contained, read-only architecture dashboard."""
import argparse
import json
from pathlib import Path
from scripts.validate_registry import ROOT, load, invariants, check_docs
from scripts.integration_evidence import load_evidence
from scripts.dependency_graph import build_graph

def render(data, snapshot=None, evidence=None):
    view = {**data, 'github_sync': snapshot, 'integration_evidence': evidence or [], 'graph': build_graph(data)}
    payload = json.dumps(view, ensure_ascii=False).replace("<", r"\u003c").replace(">", r"\u003e").replace("&", r"\u0026")
    template = (ROOT / "site" / "template.html").read_text(encoding="utf-8")
    if template.count("__REGISTRY_DATA__") != 1:
        raise ValueError("invalid dashboard template")
    return template.replace("__REGISTRY_DATA__", payload)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / "dist")
    parser.add_argument("--snapshot", type=Path, help="Local output of github_sync")
    args = parser.parse_args()
    data = load()
    invariants(data)
    check_docs(ROOT, data)
    evidence = load_evidence(data)
    snapshot = json.loads(args.snapshot.read_text(encoding="utf-8")) if args.snapshot else None
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "index.html").write_text(render(data, snapshot, evidence), encoding="utf-8")
    print("Generated", args.out / "index.html")

if __name__ == "__main__":
    main()
