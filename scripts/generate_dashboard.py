"""Generate a self-contained, read-only architecture dashboard."""
import argparse
import json
from pathlib import Path
from scripts.validate_registry import ROOT, load, invariants, check_docs
from scripts.integration_evidence import load_evidence
from scripts.dependency_graph import build_graph
from scripts.quality import seal_page, verify_page
from scripts.workflow_center import build_workflow

def render(data, snapshot=None, evidence=None, quality=None):
    graph = build_graph(data)
    view = {**data, 'github_sync': snapshot, 'integration_evidence': evidence or [], 'graph': graph, 'quality': quality, 'workflow': build_workflow(data, graph, snapshot)}
    payload = json.dumps(view, ensure_ascii=False).replace("<", r"\u003c").replace(">", r"\u003e").replace("&", r"\u0026")
    template = (ROOT / "site" / "template.html").read_text(encoding="utf-8")
    if template.count("__REGISTRY_DATA__") != 1:
        raise ValueError("invalid dashboard template")
    page = seal_page(template.replace("__REGISTRY_DATA__", payload))
    if not verify_page(page):
        raise ValueError("generated page boundary failed")
    return page

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / "dist")
    parser.add_argument("--snapshot", type=Path, help="Local output of github_sync")
    parser.add_argument("--quality", type=Path, help="Local quality report")
    args = parser.parse_args()
    data = load()
    invariants(data)
    check_docs(ROOT, data)
    evidence = load_evidence(data)
    snapshot = json.loads(args.snapshot.read_text(encoding="utf-8")) if args.snapshot else None
    quality = json.loads(args.quality.read_text(encoding="utf-8")) if args.quality else None
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "index.html").write_text(render(data, snapshot, evidence, quality), encoding="utf-8")
    print("Generated", args.out / "index.html")

if __name__ == "__main__":
    main()
