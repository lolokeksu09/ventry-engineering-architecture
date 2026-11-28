import json
import unittest
from scripts.github_sync import observe, collect, history, repo_key, targets
from scripts.integration_evidence import validate_evidence, load_evidence
from scripts.validate_registry import load
from scripts.generate_dashboard import render

AT="2026-11-28T17:00:00Z"
REV="a"*40
KEY="owner/repo"

def fixture(path):
    if path==KEY:
        return {"private":False,"full_name":"Owner/Repo","archived":False,
                "default_branch":"main","open_issues_count":4,"updated_at":AT,
                "private_note":"MUST_NOT_PUBLISH"}, "ok"
    if "/commits/" in path:
        return {"sha":REV,"commit":{"message":"MUST_NOT_PUBLISH"}}, "ok"
    if "/actions/runs?" in path:
        return {"workflow_runs":[{"id":42,"status":"completed","conclusion":"success","head_sha":REV,"updated_at":AT,"name":"MUST_NOT_PUBLISH"}]}, "ok"
    if "/issues?" in path:
        return [{"number":1,"title":"MUST_NOT_PUBLISH"},{"number":2,"pull_request":{}}],"ok"
    if "/pulls?" in path:
        return [{"number":2,"title":"MUST_NOT_PUBLISH"}],"ok"
    if path.endswith("/releases/latest"):
        return {"id":3,"tag_name":"v1.0","body":"MUST_NOT_PUBLISH","published_at":AT},"ok"
    return None,"http-404"

class SyncTests(unittest.TestCase):
    def test_public_allowlist(self):
        row=observe(KEY,True,fixture)
        self.assertEqual(row["availability"],"available")
        self.assertEqual(row["head_sha"],REV)
        self.assertEqual(row["runs"][0]["conclusion"],"success")
        self.assertEqual([x["number"] for x in row["issues"]],[1])
        self.assertEqual([x["number"] for x in row["prs"]],[2])
        self.assertEqual(row["release"]["tag"],"v1.0")
        self.assertNotIn("MUST_NOT_PUBLISH",json.dumps(row))

    def test_private_or_wrong_identity_stops_collection(self):
        for raw in [{"private":True,"full_name":KEY},{"private":False,"full_name":"other/repo"}]:
            calls=[]
            def get(path):
                calls.append(path)
                return raw,"ok"
            row=observe(KEY,True,get)
            self.assertEqual(calls,[KEY])
            self.assertEqual(row["availability"],"unverified")
            self.assertNotIn("default_branch",row)

    def test_failures_are_not_success(self):
        row=observe(KEY,True,lambda path: (None,"http-403"))
        self.assertEqual(row["availability"],"unverified")
        self.assertNotIn("runs",row)
        row=observe(KEY,True,lambda path: fixture(path) if path==KEY else (None,"http-404"))
        self.assertIsNone(row["release"])
        self.assertEqual(row["ci_result"],"http-404")
        self.assertEqual(row["runs"],[])

    def test_repo_url_boundary(self):
        for url in ["https://github.com.evil.test/owner/repo","https://evil@github.com/owner/repo","https://github.com/owner/../repo","http://github.com/owner/repo"]:
            self.assertIsNone(repo_key(url))
        self.assertEqual(repo_key("https://github.com/Owner/Repo/tree/main"),KEY)

    def test_history_bounded_and_sanitized(self):
        current={"at":AT,"total":1,"available":1,"archived":0,"unverified":0}
        prior={"history":[{"at":"2026-11-27T17:00:00Z","total":1,"available":0,"archived":0,"unverified":1,"private":"MUST_NOT_PUBLISH"},{"at":"2026-11-26T17:00:00Z","total":1,"available":9,"archived":0,"unverified":0}]}
        result=history(prior,current)
        self.assertEqual(len(result),2)
        self.assertNotIn("MUST_NOT_PUBLISH",json.dumps(result))
        self.assertEqual(result[-1],current)

    def test_sync_does_not_promote_registry(self):
        data={"engines":[{"id":"a","url":"https://github.com/owner/repo","kind":"owned-repository","status":"existing"}],"projects":[]}
        result=collect(data,fixture,at=AT)
        self.assertEqual(result["summary"]["available"],1)
        self.assertEqual(data["engines"][0]["status"],"existing")

    def test_evidence_is_separate_and_validated(self):
        data=load()
        self.assertIsInstance(load_evidence(data),list)
        row={"engine":"ecc","revision":REV,"at":AT,"gate":"Contract","result":"PASS","url":"https://github.com/owner/repo/actions/runs/42"}
        self.assertEqual(validate_evidence([row],data),[row])
        for bad in [{**row,"engine":"unknown"},{**row,"revision":"main"},{**row,"url":"https://evil.test/log"},{**row,"result":"probably"}]:
            with self.assertRaises(ValueError):
                validate_evidence([bad],data)

    def test_sync_payload_escaped(self):
        page=render(load(),{"repos":{"x":{"tag":"</script><script>alert(1)</script>"}}},[])
        self.assertNotIn("</script><script>alert(1)",page)
        self.assertIn(r"\u003c/script",page)

if __name__=="__main__":
    unittest.main()
