import copy
import unittest
from scripts.validate_registry import ROOT, load, invariants, check_docs
from scripts.generate_dashboard import render

class RegistryTests(unittest.TestCase):
    def setUp(self):
        self.data = load()

    def test_baseline(self):
        invariants(self.data)
        check_docs(ROOT, self.data)

    def test_duplicate_id(self):
        self.data["engines"].append(copy.deepcopy(self.data["engines"][0]))
        with self.assertRaisesRegex(ValueError, "duplicate IDs"):
            invariants(self.data)

    def test_duplicate_url(self):
        self.data["engines"][1]["url"] = self.data["engines"][0]["url"]
        with self.assertRaisesRegex(ValueError, "duplicate engine URLs"):
            invariants(self.data)

    def test_unproven_promotion(self):
        self.data["engines"][0].update(status="verified", revision=None, evidence=None)
        with self.assertRaisesRegex(ValueError, "requires revision and evidence"):
            invariants(self.data)

    def test_unknown_capability_owner(self):
        self.data["capabilities"][0]["primary"] = "nonexistent"
        with self.assertRaisesRegex(ValueError, "invalid capability"):
            invariants(self.data)

    def test_cycle(self):
        self.data["dependencies"][0].update(status="planned", depends_on=[1])
        with self.assertRaisesRegex(ValueError, "dependency cycle"):
            invariants(self.data)

    def test_unfinished_prerequisite(self):
        self.data["dependencies"][0]["status"] = "planned"
        self.data["dependencies"][1]["status"] = "verified"
        with self.assertRaisesRegex(ValueError, "unfinished prerequisite"):
            invariants(self.data)

    def test_reference_owner(self):
        ref = next(e["id"] for e in self.data["engines"] if e["kind"] == "reference")
        self.data["capabilities"][0]["primary"] = ref
        with self.assertRaisesRegex(ValueError, "reference cannot own"):
            invariants(self.data)

    def test_dashboard_escapes_script_end(self):
        self.data["engines"][0]["role"] = "</script><script>alert(1)</script>"
        page = render(self.data)
        self.assertNotIn("</script><script>alert(1)", page)
        self.assertIn(r"\u003c/script", page)

if __name__ == "__main__":
    unittest.main()
