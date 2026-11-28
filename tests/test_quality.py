import unittest
from scripts.quality import seal_page, verify_page, pinned, audit_dependencies, report
from scripts.generate_dashboard import render
from scripts.validate_registry import load

PAGE='<meta name="color-scheme" content="dark"><script type="application/json">{}</script><script>console.log("ok")</script>'

class QualityTests(unittest.TestCase):
    def test_hash_and_boundary(self):
        page=seal_page(PAGE)
        self.assertTrue(verify_page(page))
        self.assertFalse(verify_page(page.replace('console.log("ok")','console.log("changed")')))
        self.assertTrue(verify_page(render(load())))

    def test_reject_injected_resource(self):
        for fragment in ['<script src="https://evil.example/x.js"></script>','<img src="https://evil.example/x">','<button onclick="evil()">x</button>','<a href="javascript:evil()">x</a>','<meta http-equiv="refresh" content="0">']:
            with self.assertRaises(ValueError):
                seal_page(PAGE+fragment)

    def test_dependency_pass_and_failure(self):
        pins=[("example","1.0")]
        self.assertEqual(audit_dependencies(pins,lambda _:{"results":[{}]})["status"],"PASS")
        result=audit_dependencies(pins,lambda _:{"results":[{"vulns":[{"id":"GHSA-xxxx-yyyy-zzzz","raw":"DO_NOT_COPY"}]}]})
        self.assertEqual(result["status"],"FAIL")
        self.assertEqual(result["packages"][0]["advisories"],["GHSA-xxxx-yyyy-zzzz"])
        self.assertNotIn("DO_NOT_COPY",str(result))

    def test_unknown_is_not_pass(self):
        pins=[("example","1.0")]
        for query in [None,lambda _:{"results":[]},lambda _:{"results":[{"next_page_token":"next"}]},lambda _:{"results":[{"vulns":[{}]}]}]:
            self.assertEqual(audit_dependencies(pins,query)["status"],"NOT RUN")

    def test_local_report(self):
        self.assertTrue(pinned())
        value=report()
        self.assertTrue(all(x["status"]=="PASS" for x in value["checks"]))
        self.assertEqual(value["dependency_audit"]["status"],"NOT RUN")

if __name__=="__main__":
    unittest.main()
