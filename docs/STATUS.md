# Current handoff

**Checkpoint:** 29 November 2026 (Europe/Moscow). The [registry](../registry/README.md) holds exact engine revisions, dependencies and individual evidence records. The [Foundation work package](https://github.com/lolokeksu09/ventry-engineering-architecture/issues/8) tracks the remaining acceptance gates.

## Stage 0 — inventory verified

The current default revisions of ECC, Repomix, Playwright MCP, Maestro and Toolkit were checked. The installed owner-private plugin exposes ECC Memory Doctor. The Selectel pilot has two CPU cores, about 1.2 GiB available RAM at the last measurement, and no KVM. Keep browser and Android workloads on dedicated QA runners.

## Stage 1 — foundation blocked

| Component | Verified checkpoint | Open gate |
|---|---|---|
| ECC gateway | [ECC #3](https://github.com/lolokeksu09/ECC/pull/3) merged at [19c2add](https://github.com/lolokeksu09/ECC/commit/19c2addb3f788bf6a800f25dad27c6d880e2ae19). The installed private plugin returned `ecc.memory.doctor.v1` with `ok: true` for `project` in ordinary ChatGPT Plus. Anonymous ingress denied. | A later deployed plugin check returned a transient backend error. A repeat call returned `ok: true`. Establish and validate stable HTTPS. ECC save, search and read passed through the adapter on a local isolated vault. Repeat through the installed plugin after deployment of [ECC #7](https://github.com/lolokeksu09/ECC/pull/7). |
| Operator status, private console and diagnostics | [ECC #5](https://github.com/lolokeksu09/ECC/pull/5) landed in [ECC #4](https://github.com/lolokeksu09/ECC/pull/4), merged to main at [03ad8b1](https://github.com/lolokeksu09/ECC/commit/03ad8b13647c1a5eb320e1e49837061eb2b763a4) after [full CI](https://github.com/lolokeksu09/ECC/actions/runs/46195484319). All 16 local tests passed at `a045ff53e16095da7a9ba8605d387aefa20f6214`. The real ECC diagnostics passed 9/9 through loopback HTTPS with a disposable certificate and test issuer. The private panel returned 401 without credentials and rendered an authenticated status response with secrets omitted. | Private deployment and HTTPS operator-token acceptance with a separate `ventry:status` scope. |
| Repomix | Real fork CI and a repeat through the local MCP 2026 gateway confirmed package, read, search and denial outside the repository allowlist. Git egress was routed through the isolated test environment. | Deploy the adapter under a repository allowlist and call it from the installed plugin. |
| Playwright | Original Chromium ran the isolated fork fixture in CI. | Attach a dedicated QA worker and accept a write-free or synthetic UI fixture through the installed plugin. |
| Maestro | Fork CI built the original CLI, checked adapter policy and discovered native stdio tools. [Maestro #2](https://github.com/lolokeksu09/Maestro/pull/2) adds a real emulator and original app flow to CI. | [Device job](https://github.com/lolokeksu09/Maestro/actions/runs/46195784067) stopped at SDK license acceptance before boot. Verify the workflow fix and execute the original engine on a dedicated emulator through the deployed gateway. |
| AgentShield | [ECC #2](https://github.com/lolokeksu09/ECC/pull/2) runs original 1.6.0 in CI inventory mode. | The repeat run produced 651 findings. All 316 Azure-key matches are SHA-512 lockfile integrity digests; the skill-tampering match describes Rails database methods. Review 334 documentation and sample configuration findings before enforcing a gate. |
| Sentry | The Toolkit transport and project-scoped credentials were reviewed in source. | Verify a read-only call on an approved project with a restricted credential. |

## CI/CD baseline and pilot

[Exact-head ECC baseline](https://github.com/lolokeksu09/ECC/actions/runs/46152573126) measured 1,438 s for Coverage, including 1,288 s for JS coverage and 68 s for Python coverage. Windows full tests took 1,104 s. [Stacked gateway job](https://github.com/lolokeksu09/ECC/actions/runs/46177284254/job/141078741374) measured 3 s for both npm installs combined. Prioritize the critical path over adding a dependency cache to the short gateway job.

[ECC CI pilot](https://github.com/lolokeksu09/ECC/pull/6) reuses the two-worker pool with a serial tail for shared-checkout and timing-sensitive tests. The merged change preserves the Coverage job, test file inventory, thresholds, Python coverage and artifact. The [candidate Coverage job](https://github.com/lolokeksu09/ECC/actions/runs/46194148806/job/141131436750) took 646 s, including 515 s for JS coverage. The sorted file sets match exactly (542), with 10,966 tests passed and identical statement, branch, function and line coverage of 92.63%, 86.35%, 95.44% and 92.63%. These are one measured run per revision. Dependency-cache comparability is N/A for this scheduling change. [General CI passed](https://github.com/lolokeksu09/ECC/actions/runs/46194148806) and the pilot merged at [56affcf](https://github.com/lolokeksu09/ECC/commit/56affcfb287f6066326beb089c04612b1a1dfb22).

## Resume protocol

Finish the Foundation gates before moving to Code Intelligence, Design QA or Android Lab. The first unified pilot remains [MONOLITH](PILOT-MONOLITH.md). Record the exact source revision, execution environment, result, unresolved blocker and next action. Public evidence excludes private routing, credentials and logs.
