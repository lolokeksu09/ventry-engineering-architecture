# Architecture decision log

These are documented target design decisions from the architecture plan, not implementation claims. Reassess them using Stage 0 inventory and record changes with evidence.

| ID | Decision | Rationale | State |
|---|---|---|---|
| ADR-001 | One policy-enforcing MCP gateway; independent engine adapters | Centralize authorization without merging upstream codebases | Proposed target |
| ADR-002 | Persistent lightweight core; heavy workers on demand | Limit idle resource use and isolate workloads | Proposed target |
| ADR-003 | One capability owner; compare competing tools first | Avoid duplicate orchestration, specification and visual testing | Proposed target |
| ADR-004 | Separate public architecture from private operations | Maintain a usable public plan without exposing operational data | Adopted documentation boundary |
| ADR-005 | Evidence-driven promotion of integrations | Prevent equating catalog entries or mocks with working integrations | Adopted documentation rule |
| ADR-006 | MONOLITH as a proposed end-to-end pilot | Exercise architecture, design, device QA, performance and delivery | Proposed target |

## Recording a change
Use a new ID and date; state context, alternatives, decision, consequences, ownership, required authorization, verification and rollback. Mark proposed/accepted/superseded explicitly; link evidence where public. Avoid copying unchanged README material. Changes to implementation require the relevant repository and user authorization.
