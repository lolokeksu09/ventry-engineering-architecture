"""Generate a self-contained, read-only architecture dashboard."""
import argparse
import json
from pathlib import Path
from scripts.validate_registry import ROOT, load, invariants, check_docs

def render(data):
    payload = json.dumps(data, ensure_ascii=False).replace("<", r"\u003c").replace(">", r"\u003e").replace("&", r"\u0026")
    template = (ROOT / "site" / "template.html").read_text(encoding="utf-8")
    if template.count("__REGISTRY_DATA__") != 1:
        raise ValueError("invalid dashboard template")
    return template.replace("__REGISTRY_DATA__", payload)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / "dist")
    args = parser.parse_args()
    data = load()
    invariants(data)
    check_docs(ROOT, data)
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "index.html").write_text(render(data), encoding="utf-8")
    print("Generated", args.out / "index.html")

if __name__ == "__main__":
    main()
