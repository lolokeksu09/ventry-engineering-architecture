"""Validate explicit, public evidence records independently of GitHub metadata."""
import json
import re
from scripts.validate_registry import ROOT
from scripts.github_sync import repo_key, timestamp, sha

def validate_evidence(rows, data):
    if not isinstance(rows,list):
        raise ValueError("evidence must be a list")
    engines={e["id"] for e in data["engines"]}
    seen=set()
    for row in rows:
        if not isinstance(row,dict) or set(row)!={"engine","revision","at","gate","result","url"}:
            raise ValueError("invalid evidence fields")
        if row["engine"] not in engines or not sha(row["revision"]) or not timestamp(row["at"]):
            raise ValueError("invalid evidence identity")
        if row["result"] not in {"PASS","FAIL","NOT RUN"} or not isinstance(row["gate"],str) or not 0<len(row["gate"])<=240:
            raise ValueError("invalid evidence result")
        if not repo_key(row["url"]) or not re.fullmatch(r"https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+/(?:actions/runs/\d+(?:/job/\d+)?|commit/[0-9a-f]{40}|pull/\d+|issues/\d+)",row["url"]):
            raise ValueError("evidence URL must be a public GitHub artifact reference")
        identity=(row["engine"],row["revision"],row["gate"],row["at"])
        if identity in seen:
            raise ValueError("duplicate evidence")
        seen.add(identity)
    return rows

def load_evidence(data, root=ROOT):
    return validate_evidence(json.loads((root/"registry"/"integration-evidence.json").read_text(encoding="utf-8")),data)
