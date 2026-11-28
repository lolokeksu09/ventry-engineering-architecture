# Registry format

These five .yaml files use the strict JSON-compatible subset of YAML 1.2, deliberately avoiding implicit YAML types and parser ambiguity. Edit as JSON. Schemas in [schemas](../schemas/engine.schema.json) validate structure. Registry statuses refer to planning evidence, not live service readiness. The README catalog and registry engine URLs must match. Capability owners are proposed until verified. Stage dependencies are planning dependencies, not runtime service dependencies.

Run from repository root:

```sh
python -m pip install -r requirements-dev.txt
python -m scripts.validate_registry
python -m unittest discover -s tests -v
python -m scripts.generate_dashboard
```

Open generated dist/index.html locally. For browser QA, install requirements-ui.txt, run `python -m playwright install chromium` and `python tests/browser_dashboard.py` after generation. CI uploads the same output as an artifact. To publish Pages, enable GitHub Actions as the Pages source in repository Settings, then run Publish architecture dashboard on main (also triggered automatically by main pushes). The deployment workflow validates and runs browser tests against the exact triggering revision before publishing. It has no production endpoints, secrets or mutation capabilities. Public GitHub snapshots run daily, on main pushes and manual Pages builds. Strict upstream availability audit is manual to avoid duplicate scheduled network checks. See [GitHub Sync](../docs/GITHUB-SYNC.md).

The graph is derived by scripts/dependency_graph.py from the engine, capability and stage registries. No extra graph file needs manual updates. See [Dependency graph](../docs/DEPENDENCY-GRAPH.md).

Workflow tasks are derived from stage dependencies and statuses. Public issue/PR samples are not linked to tasks unless evidence is recorded separately. See [Workflow Center](../docs/WORKFLOW-CENTER.md).
