# Roadmap

The dependency registry ([dependencies.yaml](registry/dependencies.yaml)) owns stage IDs, prerequisites and gates. README section 8 explains the intent; [STATUS](docs/STATUS.md) owns the handoff. No stage is automatically marked complete.

| Stage | Goal | Dependencies |
|---|---|---|
| 0 | Inventory | — |
| 1 | Foundation | 0 |
| 2 | Code Intelligence | 1 |
| 3 | Design QA | 1 |
| 4 | Android Lab | 1 |
| 5 | Security and AI Quality | 1 |
| 6 | Execution | 2, 5 |
| 7 | Unified pilot | 3, 4, 6 |
| 8 | Expansion | 7 |

Resume from [STATUS](docs/STATUS.md). The [registry](registry/dependencies.yaml) supplies live stage states and computed prerequisites to the dashboard. Foundation acceptance is required before the three next stages. Expand only after an evidenced capability gap.
