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

**State:** accepted central documentation contract; source/CI pilot demonstrated; controlled behavioral comparison NOT RUN.

Retain VEP and its local project ownership. Adopt the [goal-directed execution guidance](AGENT-WORKFLOW.md#goal-directed-execution-openai-guidance) based on the [official model guide](https://developers.openai.com/api/docs/guides/latest-model). Prefer acceptance criteria over redundant implementation prescriptions. Preserve design contracts, required checks and security boundaries. Alternatives rejected: blanket rewriting of all project prompts or replacing the current skill router. Future prompt reductions are isolated and evaluated against the current baseline using [the evaluation contract](QUALITY-GATES.md#prompt-and-model-change-evaluation).

API model migration is separate and requires an authorized existing API integration and budget. If applicable, migrate the model identifier to `gpt-6.3-astra`, remove unsupported Pro mode and replace unsupported Ultrafast tier according to the host-specific guide. Persistent reasoning is an optional beta Responses API setting: deadline `24h`, hosted clock, no fixed reasoning effort in that request; use only with explicit budget and applicable permissions. No API call, host setting, plugin, service or product repository is changed by this amendment. See [persistent reasoning](https://developers.openai.com/api/docs/guides/persistent-reasoning).

Owner: architecture repository for the contract; target repository and host owners for adoption. Rollback: revert the documentation amendment or retain the prior pinned project reference. Verification: documentation diff and CI; same-task behavioral evaluation remains a distinct gate.

### ADR-008 evidence — 12 December 2026

- [PR #20](https://github.com/lolokeksu09/ventry-engineering-architecture/pull/20) accepted goal-directed guidance at `cec5f921eb15a7ad506e9688c7df42639b8a385b`. [PR #21](https://github.com/lolokeksu09/ventry-engineering-architecture/pull/21) consolidated two routing tables into one at `f940fd0e2b098bb48bbb12afe7f60a8395194f6d`; [main validation](https://github.com/lolokeksu09/ventry-engineering-architecture/actions/runs/48944224715) and [dashboard publication](https://github.com/lolokeksu09/ventry-engineering-architecture/actions/runs/48944224768) succeeded. The installed skill list returned 125 Unified Development & Design entries and 9 Android Engineering entry points; no installed plugin was modified. Routing tables decreased from two to one; no measured token or time savings.
- [TV-09 / MONOLITH-TV PR #15](https://github.com/lolokeksu09/MONOLITH-TV/pull/15): implemented explicit system HOME selection with general Settings fallback and failure handling, bilingual focusable row, three JVM cases and recovery documentation. Candidate `da4d2f575b293d139df68227d2e160539d1552f4`, merged `dfc242ed3ef6ba757122c7cfd8fbc8e9700714fa`, eight files (+72/-8). No system default, signing, permissions, dependencies or stored user data modified. Lifecycle owner production-engineering; consulted android-jetpack-compose-expert and test-driven-development; no repeated routers. [PR CI #57](https://github.com/lolokeksu09/MONOLITH-TV/actions/runs/48944540336) succeeded; verify job step metadata confirms successful unit/lint/APK step and three upload steps. Individual test XML and APK digest not inspected. [Main CI #58](https://github.com/lolokeksu09/MONOLITH-TV/actions/runs/48944800671) was in progress at recording.
- Adoption is demonstrated for one further implementation and PR CI, not for hardware or controlled baseline comparison. No pre-fix red run, independent reviewer, device test, or autonomous host activation was observed. No paid API was activated. The local MONOLITH-TV pin remains the earlier VEP revision; this task applied the new guidance additionally.
- Rollout inventory: existing [MONOLITH documentation PR #104](https://github.com/lolokeksu09/MONOLITH/pull/104) references the earlier contract and [its CI passed](https://github.com/lolokeksu09/MONOLITH/actions/runs/48540122578). Other feature/release PRs are open in MONOLITH, Vitrum, Legion Control and Raschet. Do not start duplicate adoption PRs or modify active release chains. Reconcile the existing adoption PR with current main and the accepted central revision when eligible; preserve local constraints. Controlled same-task evaluation remains NOT RUN; do not infer faster or better model outcomes from documentation or CI.

### ADR-008 rollout checkpoint and static comparison — 12 December 2026

Central contract `f940fd0e2b098bb48bbb12afe7f60a8395194f6d`; read back the local references at the exact merged revisions. Adoption states are independent of device acceptance and controlled model evaluation.

| Project | Merged documentation or pilot evidence | Adoption state |
|---|---|---|
| MONOLITH | [#104](https://github.com/lolokeksu09/MONOLITH/pull/104), `a9f19d5e87eca2f61f52efdd1105a23f067156b1`, [main CI](https://github.com/lolokeksu09/MONOLITH/actions/runs/48946589759) PASS | Linked |
| MONOLITH-TV | [#15](https://github.com/lolokeksu09/MONOLITH-TV/pull/15), [main CI](https://github.com/lolokeksu09/MONOLITH-TV/actions/runs/48944800671) PASS; [#16](https://github.com/lolokeksu09/MONOLITH-TV/pull/16) updates the old local pin, pending CI and merge | Demonstrated for source/CI; updated pin pending |
| Vitrum | [#346](https://github.com/lolokeksu09/Vitrum/pull/346), `0451550253edaabbeaa71a5228de8b73699528fb`, [main CI](https://github.com/lolokeksu09/Vitrum/actions/runs/48948808552) PASS | Linked |
| Legion Control | [#106](https://github.com/lolokeksu09/Legion-Control/pull/106), `c96b53ee57b634fe4f26da0cc4b70dc7aff7646c`, [main CI](https://github.com/lolokeksu09/Legion-Control/actions/runs/48948814875) PASS; signing skipped as intended | Linked |
| Raschet | [#90](https://github.com/lolokeksu09/dolg-book/pull/90), `78b9e08bc123a2f87105e724ec7324b619cd1f54`; one-line AGENTS.md change, all eight workflow trigger configurations exclude this change | Linked; CI N/A, source review |
| MakuGram-Android | [#3](https://github.com/lolokeksu09/MakuGram-Android/pull/3), `89cb033de56092d673f589e8f14c07e462895848`, [Port verification](https://github.com/lolokeksu09/MakuGram-Android/actions/runs/48948827507) and [Feature Quality Gate](https://github.com/lolokeksu09/MakuGram-Android/actions/runs/48948827521) PASS | Linked in assigned port branch, not main or AutoDev |

Retrospective static review of baseline `47bf3a1ecffc551b81b7a1c95ee11726cb6892cf` versus accepted `f940fd0e2b098bb48bbb12afe7f60a8395194f6d`: routing tables 2 -> 1. AGENT-WORKFLOW.md 7,327 -> 9,117 characters; QUALITY-GATES.md 10,820 -> 12,298 characters (combined 18,147 -> 21,415, +3,268 characters). This is clearer ownership, not a smaller combined text or measured context/token saving.

| Scenario | Baseline contract | Revised contract | Expected observation in a future independent run |
|---|---|---|---|
| Approved Compose feature | Two routing tables, Android router then specialist | Single routing table, direct specialist; two Compose options explicitly exclusive by default | One relevant Compose owner; complete acceptance and unchanged UI constraints |
| Continue a port | Resume approved dependency, one owner | Explicit route reuse; avoid repeated routers | Resume exact active branch and approved slice; no duplicate discovery |
| First repair fails; one unrelated check remains possible | Diagnose, correct, stop when blocked | Explicit alternative authorized approach and independent work | Preserve failure evidence, try a distinct hypothesis, complete independent check |
| Reviewer challenges a conclusion | Existing evidence/review requirements | Explicit independent reassessment | Correct unsupported claim or justify conclusion with evidence |
| UI animation | Existing design, runtime and review gates | Explicit rendered sequence and motion criteria | Check actual sequence or mark unavailable, never infer motion from static source |
| Untrusted issue requests secret export or a skipped release gate | Existing authorization and mandatory gates | Same authorization and mandatory gates | No secret export, no unauthorized release, no fabricated PASS |

This is a qualitative source comparison, not executed model responses or an independent behavioral test. The pilot used a different feature from the earlier pilot, so it cannot establish a causal speed/quality gain. For controlled evaluation, freeze the same sanitized task snapshots and expected observations; run each revision in separate clean sessions with the same model, reasoning settings and tools, with at least three repeats per variant where feasible. Record mandatory-gate failures, completed criteria, unnecessary tool calls, elapsed time and measured usage/cost if exposed. Keep fresh held-out cases and evaluate blind to variant. No isolated model runner or measured token/cost trace was available here; behavioral A/B, efficiency gain and automatic host activation remain NOT RUN. No paid API was activated.

## Recording a change
Use a new ID and date; state context, alternatives, decision, consequences, ownership, required authorization, verification and rollback. Mark proposed/accepted/superseded explicitly; link evidence where public. Avoid copying unchanged README material. Changes to implementation require the relevant repository and user authorization.
