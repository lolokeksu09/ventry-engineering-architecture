"""Read-only public repository availability check; no integration claims."""
import json
import os
import re
import sys
import urllib.error
import urllib.request
from scripts.validate_registry import load

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None

def main():
    targets = set()
    for e in load()["engines"]:
        if e["url"]:
            match = re.fullmatch(r"https://github\.com/([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)(?:/[A-Za-z0-9_./-]+)?", e["url"])
            if not match:
                raise ValueError("unexpected upstream URL")
            targets.add(match.group(1).lower())
    headers = {"Accept":"application/vnd.github+json","User-Agent":"ventry-architecture-check"}
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = "Bearer " + token
    opener = urllib.request.build_opener(NoRedirect())
    failures = 0
    for target in sorted(targets):
        try:
            request = urllib.request.Request("https://api.github.com/repos/" + target, headers=headers)
            with opener.open(request, timeout=15) as response:
                info = json.load(response)
            if info.get("private") is not False:
                raise ValueError("not public")
            print(target, "ARCHIVED" if info.get("archived") else "AVAILABLE")
        except (urllib.error.URLError, TimeoutError, ValueError) as exc:
            failures += 1
            print(target, "UNVERIFIED", type(exc).__name__, getattr(exc,"code",""))
    print(f"Checked {len(targets)} repositories; {failures} unverified")
    return 1 if failures else 0

if __name__ == "__main__":
    sys.exit(main())
