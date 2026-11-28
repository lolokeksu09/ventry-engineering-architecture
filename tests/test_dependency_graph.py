import copy
import unittest
from scripts.validate_registry import load
from scripts.dependency_graph import build_graph, prerequisite_closure

class GraphTests(unittest.TestCase):
    def setUp(self):
        self.data = load()
        self.graph = build_graph(self.data)

    def test_nodes_are_complete_and_unique(self):
        nodes = self.graph["nodes"]
        self.assertEqual(len(nodes), sum(len(self.data[k]) for k in ("engines","capabilities","dependencies")))
        self.assertEqual(len({n["id"] for n in nodes}), len(nodes))

    def test_edges_match_registry_exactly(self):
        expected = set()
        for row in self.data["capabilities"]:
            target = f"capability:{row['id']}"
            expected.add((f"engine:{row['primary']}",target,"primary"))
            expected.update((f"engine:{x}",target,"related") for x in row["related"])
        for row in self.data["dependencies"]:
            target = f"stage:{row['id']}"
            expected.update((f"stage:{x}",target,"prerequisite") for x in row["depends_on"])
            expected.update((f"engine:{x}",target,"stage-component") for x in row["engines"])
        actual = {(e["source"],e["target"],e["kind"]) for e in self.graph["edges"]}
        self.assertEqual(expected,actual)
        self.assertEqual(len(actual),len(self.graph["edges"]))

    def test_expansion_requires_all_previous_stages(self):
        self.assertEqual(prerequisite_closure(self.graph,"stage:8"),[f"stage:{n}" for n in range(8)])
        self.assertEqual(prerequisite_closure(self.graph,"stage:0"),[])
        self.assertEqual(prerequisite_closure(self.graph,"engine:ecc"),[])

    def test_invalid_engine_reference_is_rejected(self):
        data = copy.deepcopy(self.data)
        data["capabilities"][0]["primary"] = "nonexistent"
        with self.assertRaisesRegex(ValueError,"invalid graph edge"):
            build_graph(data)

    def test_duplicate_edge_is_rejected(self):
        data = copy.deepcopy(self.data)
        data["dependencies"][1]["engines"].append(data["dependencies"][1]["engines"][0])
        with self.assertRaisesRegex(ValueError,"duplicate graph edge"):
            build_graph(data)

    def test_graph_does_not_promote_status(self):
        original = copy.deepcopy(self.data)
        build_graph(self.data)
        self.assertEqual(original,self.data)

if __name__ == "__main__":
    unittest.main()
