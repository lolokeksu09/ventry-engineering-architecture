# Dependency graph

The v0.7 explorer derives all nodes and directed edges from canonical public registries at build time. It does not infer actual runtime calls, data flows, project dependencies or integration readiness. Projects and skills remain in their own catalog sections because the current registries do not define graph edges for them.

| Edge | Source | Target | Meaning |
|---|---|---|---|
| primary | engine | capability | Proposed or recorded primary owner |
| related | engine | capability | Related tool, not a required dependency |
| prerequisite | stage | stage | Explicit prerequisite of the target stage |
| stage-component | engine | stage | Component listed for that stage, not a live runtime dependency |

The explorer uses a focused neighborhood (incoming and outgoing links), avoiding a dense unreadable all-node chart. Select any node by type and search, follow related nodes, go back, filter edge kinds, open the original catalog detail and inspect transitive stage prerequisites. Mobile uses stacked lanes; desktop uses three columns with SVG connections computed from actual node positions. Mobile uses labelled direction lanes instead of crossing lines. The graph exposes all nodes, including isolated candidates. No new JS library or external requests.

## Verification
Unit tests check exact registry correspondence, duplicate and invalid edges, stage closure and no status promotion. Chromium checks graph search, edge filtering, navigation, catalog drill-down, empty results and overflow at both viewports. Deployment is separately verified by Pages.
