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
| Release | Final commit, required CI, correct signed artifact/version/digest and compatibility checks |
| Deployment | Deployed revision, live smoke and health checks, rollback/recovery evidence |

A successful build is not a device test. A successful mock is not proof of upstream integration. A successful request is not proof of authorization enforcement. A screenshot is not proof of functionality. For failures fix root cause in scope, rerun affected gates, and disclose unresolved findings.

## Evidence record
Record in the responsible PR, issue or approved private operational log:
- Task and acceptance criterion.
- Repository, exact SHA, tool version and environment/variant.
- Command or observed interaction; expected versus actual.
- Gate state; evidence link/digest; limitations.
- Follow-up or rollback action.

The public architecture repository may contain sanitized summaries and public evidence links only. See [SECURITY.md](../SECURITY.md).
