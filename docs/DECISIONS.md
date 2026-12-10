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

| ADR-007 | VEP: shared delivery contract and one owner per phase | Reuse existing routing, quality and project instructions without duplicate catalogs or workflows | Proposed adoption; project pilot required |

### ADR-007 — 10 December 2026

Context: engineering packages overlap in lifecycle, review and testing. Alternatives: merge all skills into a new package (high maintenance), duplicate standards in every project (drift), or reference one central contract (selected). VEP extends the existing [agent workflow](AGENT-WORKFLOW.md#ventry-engineering-protocol-vep) and [quality gates](QUALITY-GATES.md#vep-patch-completion-and-self-correction). The architecture repository owns the contract; target repositories own their implementation, CI and release rules. No host configuration or runtime access is implied. Verify documentation and one authorized project pilot before broad rollout; revert a project pointer independently if it conflicts with local requirements.

## Recording a change
Use a new ID and date; state context, alternatives, decision, consequences, ownership, required authorization, verification and rollback. Mark proposed/accepted/superseded explicitly; link evidence where public. Avoid copying unchanged README material. Changes to implementation require the relevant repository and user authorization.
