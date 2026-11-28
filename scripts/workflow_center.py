"""Derive a planning queue and public GitHub work samples without changing state."""
from scripts.dependency_graph import prerequisite_closure
from scripts.github_sync import repo_key, timestamp, number

TRACKER = "https://github.com/lolokeksu09/ventry-engineering-architecture"

def build_workflow(data, graph, snapshot=None):
    stages = {r["id"]:r for r in data["dependencies"]}
    engines = {r["id"]:r for r in data["engines"]}
    tasks = []
    for stage in sorted(stages.values(), key=lambda s:s["id"]):
        closure = sorted(int(key.split(":")[1]) for key in prerequisite_closure(graph,f"stage:{stage['id']}"))
        blockers = [i for i in closure if stages[i]["status"] != "verified"]
        status = stage["status"]
        if status == "verified" and blockers:
            raise ValueError("verified workflow stage has unfinished prerequisites")
        if status == "verified":
            state = "complete"
        elif blockers or status == "blocked":
            state = "blocked"
        elif status == "in-progress":
            state = "active"
        else:
            state = "ready"
        tasks.append({"id":stage["id"],"name":stage["name"],"registry_status":status,
                      "state":state,"depends_on":stage["depends_on"],"blockers":blockers,
                      "engines":[{"id":i,"name":engines[i]["name"]} for i in stage["engines"]],
                      "gate":stage["gate"]})
    targets = {}
    for row in [*filter(lambda e:e["kind"]=="owned-repository",data["engines"]),*data["projects"]]:
        key = repo_key(row.get("url"))
        if key and key not in targets:
            targets[key] = row["name"]
    repos = snapshot.get("repos",{}) if isinstance(snapshot,dict) else {}
    if not isinstance(repos,dict):
        repos={}
    samples=[]
    for key,name in sorted(targets.items()):
        observed=repos.get(key,{})
        if not isinstance(observed,dict) or observed.get("repo")!=key or observed.get("availability") not in {"available","archived"}:
            observed={}
        for kind in ("issues","prs"):
            result=observed.get(kind+"_result")
            rows=observed.get(kind,[])
            known=result=="ok" and isinstance(rows,list)
            items=[]
            seen=set()
            for item in rows[:5] if known else []:
                if isinstance(item,dict) and number(item.get("number")) and item["number"] not in seen:
                    seen.add(item["number"])
                    items.append({"number":item["number"],"updated_at":timestamp(item.get("updated_at"))})
            samples.append({"repo":key,"name":name,"kind":kind,
                            "state":"observed" if known else "unknown","items":items})
    return {"tracker":TRACKER,"tasks":tasks,"samples":samples,
            "collected_at":timestamp(snapshot.get("collected_at")) if isinstance(snapshot,dict) else None}
