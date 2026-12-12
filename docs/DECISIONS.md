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
| ADR-007 | VEP: shared delivery contract and one owner per phase | Reuse existing routing, quality and project instructions without duplicate catalogs or workflows | Central contract accepted; feature workflow demonstrated in CI; device acceptance open |

### ADR-007 — 10 December 2026

Context: engineering packages overlap in lifecycle, review and testing. Alternatives: merge all skills into a new package (high maintenance), duplicate standards in every project (drift), or reference one central contract (selected). VEP extends the existing [agent workflow](AGENT-WORKFLOW.md#ventry-engineering-protocol-vep) and [quality gates](QUALITY-GATES.md#vep-patch-completion-and-self-correction). The architecture repository owns the contract; target repositories own their implementation, CI and release rules. No host configuration or runtime access is implied. Verify documentation and one authorized project pilot before broad rollout; revert a project pointer independently if it conflicts with local requirements.

### Pilot evidence — 10 December 2026

- Central contract accepted in [PR #17](https://github.com/lolokeksu09/ventry-engineering-architecture/pull/17), [validation run](https://github.com/lolokeksu09/ventry-engineering-architecture/actions/runs/48533936693), revision `47bf3a1ecffc551b81b7a1c95ee11726cb6892cf`.
- MONOLITH-TV selected because no open PR or active CI was observed before the pilot. [PR #13](https://github.com/lolokeksu09/MONOLITH-TV/pull/13) changes only AGENTS.md; [PR CI](https://github.com/lolokeksu09/MONOLITH-TV/actions/runs/48535779562) passed existing unit, lint and four preview-build checks, with artifact upload. The pinned references were read back from [merged AGENTS.md](https://github.com/lolokeksu09/MONOLITH-TV/blob/45eeb3e299d3cf038c77301f646ea1672ade14b0/AGENTS.md). Adoption state: **linked**. [Main CI](https://github.com/lolokeksu09/MONOLITH-TV/actions/runs/48536119201) was still running when this record was prepared.
- The documentation pilot is not proof of automatic host activation, functional-patch execution, hardware acceptance or production readiness. Demonstrate the workflow on the next authorized real project task, recording actual loaded skills, scope, revision and applicable evidence before broad rollout.
- Vitrum has compatible engineering changes in [PR #296](https://github.com/lolokeksu09/Vitrum/pull/296), included in the active [qualification PR #303](https://github.com/lolokeksu09/Vitrum/pull/303). Do not alter the qualification branch as part of this rollout. After the pilot demonstration, reconcile the local contract and add the pinned reference in an independent eligible change.

### Functional pilot evidence — 10 December 2026

- [MONOLITH-TV TV-08 / PR #14](https://github.com/lolokeksu09/MONOLITH-TV/pull/14): coherent catalog-refresh and error-recovery feature, 11 scoped files; candidate `932380c7ca9a2602a703667824c5390080a09d49`, merged source `258e0d41a39744fc39fb572bee79db5230743e35`. Recorded lifecycle owner production-engineering, android-architecture-data (pinned original consulted), test-driven-development guidance and verification-before-completion. No pre-fix red run or independent reviewer claimed.
- [PR CI #55](https://github.com/lolokeksu09/MONOLITH-TV/actions/runs/48537116597) job 149119254109 logs confirmed successful execution of four preview assembly tasks, fresh testDebugUnitTest and lintDebug; three artifact uploads succeeded. Individual XML testcase results were not retrieved; unsupported earlier local smoke-run claim was withdrawn in the PR. [Post-merge CI #56](https://github.com/lolokeksu09/MONOLITH-TV/actions/runs/48538592273) was in progress at recording.
- Adoption is **demonstrated for source implementation and CI**, not complete device acceptance or a measured improvement over other workflows. Actual broadcast delivery, focus/navigation, failure recovery on BOXY, screenshot review and permanent signing remain unverified. No release or device mutation. No failed gate was observed to demonstrate self-correction; host auto-activation is not proven.
- Next: reconcile project-local rules with the pinned contract in isolated documentation changes when release chains permit. Preserve each project's mandatory checks; no automatic merge, release or duplication of existing engineering workflows. Complete TV-08 device acceptance separately before claiming feature readiness.

### ADR-008 — 12 December 2026: goal-directed prompting

**State:** proposed central documentation amendment; behavioral evaluation not run.

Retain VEP and its local project ownership. Adopt the [goal-directed execution guidance](AGENT-WORKFLOW.md#goal-directed-execution-openai-guidance) based on the [official model guide](https://developers.openai.com/api/docs/guides/latest-model). Prefer acceptance criteria over redundant implementation prescriptions. Preserve design contracts, required checks and security boundaries. Alternatives rejected: blanket rewriting of all project prompts or replacing the current skill router. Future prompt reductions are isolated and evaluated against the current baseline using [the evaluation contract](QUALITY-GATES.md#prompt-and-model-change-evaluation).

API model migration is separate and requires an authorized existing API integration and budget. If applicable, migrate the model identifier to `gpt-6.3-astra`, remove unsupported Pro mode and replace unsupported Ultrafast tier according to the host-specific guide. Persistent reasoning is an optional beta Responses API setting: deadline `24h`, hosted clock, no fixed reasoning effort in that request; use only with explicit budget and applicable permissions. No API call, host setting, plugin, service or product repository is changed by this amendment. See [persistent reasoning](https://developers.openai.com/api/docs/guides/persistent-reasoning).

Owner: architecture repository for the contract; target repository and host owners for adoption. Rollback: revert the documentation amendment or retain the prior pinned project reference. Verification: documentation diff and CI; same-task behavioral evaluation remains a distinct gate.

## Recording a change
Use a new ID and date; state context, alternatives, decision, consequences, ownership, required authorization, verification and rollback. Mark proposed/accepted/superseded explicitly; link evidence where public. Avoid copying unchanged README material. Changes to implementation require the relevant repository and user authorization.
