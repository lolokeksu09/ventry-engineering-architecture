"""Derive a directed planning graph from the canonical registries."""
from collections import defaultdict, deque

def build_graph(data):
    nodes = {}
    edges = []
    def add(kind, row):
        key = f"{kind}:{row['id']}"
        if key in nodes:
            raise ValueError(f"duplicate graph node: {key}")
        nodes[key] = {"id": key, "kind": kind, "ref": row["id"],
                      "name": row["name"], "status": row.get("status", row.get("state"))}
        if kind == "engine":
            nodes[key]["group"] = row["group"]
    for key, kind in (("engines","engine"),("capabilities","capability"),("dependencies","stage")):
        for row in data[key]:
            add(kind, row)
    seen = set()
    def edge(source, target, kind):
        if source not in nodes or target not in nodes or source == target:
            raise ValueError(f"invalid graph edge: {source} {target}")
        identity = (source, target, kind)
        if identity in seen:
            raise ValueError(f"duplicate graph edge: {identity}")
        seen.add(identity)
        edges.append({"source":source,"target":target,"kind":kind})
    for row in data["capabilities"]:
        target = f"capability:{row['id']}"
        edge(f"engine:{row['primary']}", target, "primary")
        for ref in row["related"]:
            edge(f"engine:{ref}", target, "related")
    for row in data["dependencies"]:
        target = f"stage:{row['id']}"
        for ref in row["depends_on"]:
            edge(f"stage:{ref}", target, "prerequisite")
        for ref in row["engines"]:
            edge(f"engine:{ref}", target, "stage-component")
    return {"nodes": list(nodes.values()), "edges": edges}

def prerequisite_closure(graph, node):
    """Transitive stage prerequisites only; never infer engine dependencies."""
    incoming = defaultdict(list)
    for edge in graph["edges"]:
        if edge["kind"] == "prerequisite":
            incoming[edge["target"]].append(edge["source"])
    result = set()
    queue = deque(incoming[node])
    while queue:
        key = queue.popleft()
        if key not in result:
            result.add(key)
            queue.extend(incoming[key])
    return sorted(result)
