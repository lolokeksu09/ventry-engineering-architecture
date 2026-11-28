import copy
import unittest
from scripts.validate_registry import load
from scripts.dependency_graph import build_graph
from scripts.workflow_center import build_workflow

class WorkflowTests(unittest.TestCase):
    def setUp(self):
        self.data=load()
    def build(self,snapshot=None):
        return build_workflow(self.data,build_graph(self.data),snapshot)
    def test_queue_and_transitive_blockers(self):
        for stage in self.data["dependencies"]:
            stage["status"] = "planned"
        rows=self.build()["tasks"]
        self.assertEqual(len(rows),len(self.data["dependencies"]))
        self.assertEqual(rows[0]["state"],"ready")
        self.assertEqual(rows[8]["blockers"],list(range(8)))
        self.assertEqual(rows[8]["state"],"blocked")
    def test_state_transitions(self):
        self.data["dependencies"][0]["status"]="verified"
        self.data["dependencies"][1]["status"]="in-progress"
        rows=self.build()["tasks"]
        self.assertEqual(rows[0]["state"],"complete")
        self.assertEqual(rows[1]["state"],"active")
        self.assertEqual(rows[2]["state"],"blocked")
        self.assertNotIn(0,rows[2]["blockers"])
        self.data["dependencies"][1]["status"]="verified"
        self.assertEqual(self.build()["tasks"][2]["state"],"ready")
    def test_explicit_block_and_invalid_completion(self):
        self.data["dependencies"][0]["status"]="blocked"
        self.assertEqual(self.build()["tasks"][0]["state"],"blocked")
        self.data["dependencies"][1]["status"]="verified"
        with self.assertRaisesRegex(ValueError,"unfinished prerequisites"):
            self.build()
    def test_unknown_is_not_empty_observation(self):
        samples=self.build()["samples"]
        self.assertTrue(samples)
        self.assertTrue(all(x["state"]=="unknown" for x in samples))
    def test_samples_are_scoped_and_sanitized(self):
        snapshot={"collected_at":"2026-11-28T18:00:00Z","repos":{
            "lolokeksu09/ecc":{"repo":"lolokeksu09/ecc","availability":"available","issues_result":"ok","issues":[{"number":12,"title":"DO_NOT_COPY"},{"number":12},{"number":-1}],"prs_result":"ok","prs":[]},
            "other/private":{"repo":"other/private","availability":"available","issues_result":"ok","issues":[{"number":99}]}}}
        value=self.build(snapshot)
        rows=[x for x in value["samples"] if x["repo"]=="lolokeksu09/ecc"]
        self.assertEqual(rows[0]["items"],[{"number":12,"updated_at":None}])
        self.assertEqual(rows[1]["state"],"observed")
        self.assertEqual(rows[1]["items"],[])
        self.assertNotIn("DO_NOT_COPY",str(value))
        self.assertNotIn("other/private",str(value))
    def test_no_mutations(self):
        original=copy.deepcopy(self.data)
        self.build()
        self.assertEqual(original,self.data)

if __name__=="__main__":
    unittest.main()
