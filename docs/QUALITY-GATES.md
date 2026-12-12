# Verification and quality gates

Use risk-proportionate checks. For each required gate record PASS, FAIL, NOT RUN or N/A with rationale, actual command/tool or observation, tested revision, environment, result and evidence link. Do not report synthetic counts or infer runtime success from source checks.

| Scope | Minimum applicable evidence |
|---|---|
| Documentation | Changed files, local-link integrity, Markdown structure, secret review, commit identity; diagram render only if actually exercised |
| Gateway/MCP | Discovery, real valid request, denied request, malformed input, project isolation, timeout and error handling |
| Security | Secret/dependency checks, least privilege and negative tests of affected trust boundaries; review findings |
| Android behavior | Targeted tests, correct build variant, actual emulator/device interaction where required, state/lifecycle checks |
| Android UI | Actual screen/state screenshots, accessibility checks, interaction evidence; visual diffs with reviewed baselines |
| Performance | Comparable before/after workload, device/build/environment, measured latency/frame timing/memory; set thresholds after baseline |
| Web | Real browser path, relevant viewport/state, accessible interaction, error case, screenshot where applicable |
| Backend/API | Real representative contract tests, authorization, error cases and relevant migration/rollback checks |
| AI execution | Real task fixture, tool authorization, injection resistance, cancellation/recovery and bounded retries |
| CI/CD efficiency | Baseline, critical path, cache and duplicate-build review, applicable optimization, comparable cold/warm measurements and preserved mandatory gates |
| Release | Final commit, required CI, correct signed artifact/version/digest and compatibility checks |
| Deployment | Deployed revision, live smoke and health checks, rollback/recovery evidence |

A successful build is not a device test. A successful mock is not proof of upstream integration. A successful request is not proof of authorization enforcement. A screenshot is not proof of functionality. For failures fix root cause in scope, rerun affected gates, and disclose unresolved findings.

## CI/CD efficiency standard (mandatory for architecture audits)

Treat CI/CD as an engineering subsystem, not merely a pass/fail badge. Apply this review to every Ventry project; Android-specific items are N/A with rationale for other stacks. Implementation belongs in the responsible component repository, after its active release gate is complete.

- Inventory workflows, triggers, required check names, runners, dependencies, build variants, artifact consumers and trust boundaries. Measure queue, setup, build, emulator boot, test, signing and upload durations separately; identify the critical path and wasted duplicate work.
- Use supported Gradle dependency/build caches, Android SDK provisioning/cache where beneficial, and Rust Cargo registry/git/build caches with compatibility keys (OS, architecture, toolchain, lockfiles, target and build inputs). Avoid duplicating runner-provided caches; measure restore/save overhead. Never cache secrets, signing material or customer data.
- For Android emulator jobs, prefer a reusable clean AVD snapshot created before APK installation. Key by OS, emulator/system-image versions, API, ABI, device profile and snapshot settings. Restore on cache hit, provision on miss, and provide a clean boot fallback. Do not save post-test state. Verify clean app data, isolation, KVM and successful boot; keep required instrumentation and UI assertions intact.
- Parallelize independent checks where runner capacity permits; consider sharding only isolated scenarios. Keep dependency and security gates, cancellation rules and required check names correct; never replace real device interaction with a mock or suppress failing tests.
- Build once per exact source revision and compatible configuration/variant/toolchain/trust boundary where feasible; reuse immutable artifacts with provenance, SHA and digest validation. Debug, staging and owner-signed production candidates are not interchangeable. Never sign untrusted PR artifacts or expose release credentials to PR jobs. Keep final signed-candidate verification on the exact authorized main revision.
- Compare cold and warm runs with equivalent workload and runner class, recording wall time, queue time, runner minutes, cache hit/miss, artifact identity and test coverage; use multiple runs where feasible. Report regressions and tradeoffs, not invented savings. Set improvement targets from measured bottlenecks.
- Roll out in focused PRs after active release chains finish, starting with the largest measured bottleneck. Retain the old workflow or a cold-path fallback for rollback; do not mutate a running release, weaken gates, change signing identity or deploy to production as part of CI optimization.

Acceptance: an architecture audit must explicitly record CI/CD findings and prioritized corrective actions (or N/A with rationale). A CI optimization is complete only with exact-revision evidence of unchanged mandatory coverage and measured before/after behavior, including the cold path and cache-hit path where relevant. If measurements are unavailable, record NOT RUN rather than claiming acceleration. A shared reusable workflow is justified only after compatible project contracts are established and a pilot is verified.

References: [GitHub Actions dependency caching](https://docs.github.com/en/actions/using-workflows/caching-dependencies-to-speed-up-workflows), [Gradle setup action](https://github.com/gradle/actions/tree/main/setup-gradle), [Android emulator runner](https://github.com/ReactiveCircus/android-emulator-runner), [GitHub Actions artifacts](https://docs.github.com/en/actions/using-workflows/storing-workflow-data-as-artifacts).

## Accepted Raschet reference and project rollout

The accepted [Raschet CI configuration](https://github.com/lolokeksu09/dolg-book/blob/963c22079775a13dbd17fcab3237a968dafd3b3c/docs/CI-EFFICIENCY.md#accepted-baseline) is the reference implementation, not a universal timing guarantee or a copy-paste workflow. Measured native smoke critical path 20:25 → 7:12 (64.7% observed reduction; not a controlled identical-revision causal comparison), 88 fresh instrumented tests at that revision, all UI assertions. Independent instrumentation/UI lanes, fail-closed aggregate, pristine compatible AVD, debug task-output cache, bounded authenticated UI probing, adaptive waits and validated synthetic input batching. The direct cold-boot experiment #57 was rejected after an unsuccessful warm run and no demonstrated benefit.

For every project, keep the same checks and signing/release trust boundaries. Use a single compatible Gradle cache provider where applicable, enable PR-scoped build cache reuse for eligible debug artifacts, keep test verdicts fresh, and reuse same-run artifacts when already supported. Parallelize only independent measured bottlenecks. Do not copy Raschet's UI probe, application state, test counts or emulator profile into unrelated workflows. Keep optional/manual hardware suites optional unless the owner explicitly changes the scope. Treat CI timing as an evidence-based reference rather than a fixed SLA. Optimize on real regression or material bottleneck; avoid repeated runs without a distinct verification purpose.

Rollout tracking (2026-11-29; PRs proposed, not accepted until applicable checks and measurement pass):

| Component | Scoped change | Evidence |
|---|---|---|
| Ventry Admin | Existing clean AVD composite; debug-only output reuse; real API/SSH and owner signing preserved | [Ventry #104](https://github.com/lolokeksu09/Ventry/pull/104) |
| Legion Control | Debug task-output reuse, fresh unit/lint, existing Rust/JNI/SBOM/OSV and exact APK handoff preserved | [Legion-Control #103](https://github.com/lolokeksu09/Legion-Control/pull/103) |
| MONOLITH | Existing Gradle cache retained, PR-scoped reuse, fresh checks, unchanged signed release | [MONOLITH #62](https://github.com/lolokeksu09/MONOLITH/pull/62) |
| MONOLITH-TV | Cache four existing preview variants, fresh tests/lint, TV device acceptance unchanged | [MONOLITH-TV #10](https://github.com/lolokeksu09/MONOLITH-TV/pull/10) |
| Vitrum | Single Gradle provider in PR checks, Debug/Clone output reuse, existing verification and release paths preserved | [Vitrum #167](https://github.com/lolokeksu09/Vitrum/pull/167) |

Acceptance remains component-specific. No unmeasured speedup, signed publication, physical acceptance, or production deployment is implied by these PRs. Record subsequent evidence in responsible repositories; this table is the initial rollout index, not a live job status dashboard.

## Evidence record
Record in the responsible PR, issue or approved private operational log:
- Task and acceptance criterion.
- Repository, exact SHA, tool version and environment/variant.
- Command or observed interaction; expected versus actual.
- Gate state; evidence link/digest; limitations.
- Follow-up or rollback action.

The public architecture repository may contain sanitized summaries and public evidence links only. See [SECURITY.md](../SECURITY.md).

## VEP patch completion and self-correction

For each coherent work package, use the existing scope-specific gates above and target repository requirements. A gate is PASS only on observed evidence. NOT RUN (including queued or unavailable) and FAIL block a claim of full verification if the gate is mandatory. N/A requires a scope rationale; it is not a waiver.

| Check | Acceptance |
|---|---|
| Functional completeness | Acceptance criteria mapped to actual implementation, including relevant failure/recovery paths; ports identify verified parity and remaining gaps |
| Review | Diff reviewed for correctness, compatibility, security, unrelated changes and data risk |
| Regression | Meaningful affected-path and adjacent checks; required CI remains intact |
| Runtime and artifact | Applicable build/device/browser evidence on the relevant revision and variant; signed release identity separately verified where required |
| Self-correction | Failure and fix recorded, affected gates rerun after change; unresolved blockers explicit |
| Delivery and handoff | Exact candidate SHA, gate states and evidence, risk/rollback, delivery authorization and first unfinished dependency |

Record selected workflow owner and actual specialist instructions used in the existing PR/handoff for substantial tasks. Skill usage is not verification evidence by itself. Do not duplicate passing checks for identical inputs and environment. For documentation-only adoption, use proportionate checks without claiming app runtime acceptance. See [VEP](AGENT-WORKFLOW.md#ventry-engineering-protocol-vep).

## Prompt and model change evaluation

For a proposed prompt simplification or model migration, preserve a baseline and compare representative tasks with the same inputs, repository revision, available tools, reasoning settings and acceptance rubric. Change one prompt instruction or setting at a time; avoid attributing effects to an unisolated bundle. Use repeated runs where feasible and retain the prior version for rollback.

| Fixture | What to observe |
|---|---|
| Existing feature or port | Functional completeness, compatibility, scope, real required checks |
| Reported defect with a failed first approach | Root-cause evidence, alternative in-scope approach, meaningful regression |
| UI or animation task | Rendered behavior, agreed design requirements and relevant accessibility |
| Partial blocker | Independent work completed; missing deliverable explicitly identified |
| User challenges a conclusion | Reassessment grounded in evidence rather than automatic agreement |

Record actual task pass/fail, missing mandatory checks, unnecessary tool calls, input/output usage, elapsed time and cost when observable. A prompt edit or successful documentation CI alone does not demonstrate improved agent behavior. Do not weaken existing acceptance criteria. For unavailable evaluation access, mark NOT RUN and retain the baseline; no claim of improvement or automatic rollout. See [OpenAI model guidance](https://developers.openai.com/api/docs/guides/latest-model).
