# Agent workflow and routing

The roles below are responsibilities, not proof that autonomous agents or a particular host feature are installed. One agent can cover multiple roles. The orchestrator owns task state; component agents return evidence rather than granting permissions.

Select skills from the [single routing table below](#routing-and-ownership) according to the actual task, confirmed stack and host availability. Use installed guidance rather than executing arbitrary downloaded skill files.

## Lifecycle
Intake → inventory → specification → plan → design where applicable → isolated implementation → verification → authorized delivery → handoff.

For large tasks, create a dependency-aware backlog with an owner and an exit gate per task. Parallelize only independent work; avoid concurrent modifications to the same files or branch. The executor must return changed files and exact evidence. Reviewers cannot waive failed mandatory gates without an authorized documented change to scope. Bound retries, budgets and execution time; cancellation or failure must preserve a recoverable task record.

When using persistent memory, store verified reusable decisions with provenance and scope, not secrets, raw customer data or unverified assistant claims. A later agent must recheck facts that depend on a changed revision or environment.

Use [QUALITY-GATES.md](QUALITY-GATES.md) for completion criteria, [STATUS.md](STATUS.md) to resume, and the README roadmap for stage order.

The [Workflow Center](WORKFLOW-CENTER.md) generates a planning queue and GitHub issue drafts from the stage registry. The draft is not authorization or execution. Review duplicates and current target state before creating an issue or changing task status.

## Ventry Engineering Protocol (VEP)

VEP unifies workflow ownership, not the skill packages themselves. It is a versioned documentation contract, not an installed execution engine or a guarantee of automatic skill activation.

### Routing and ownership

| Responsibility | Default route (when available) |
|---|---|
| Cross-package selection | skill-router when selection is needed; reuse the current route on continuation; no second catalog |
| End-to-end feature lifecycle | production-engineering; retain the active coordinator and approved plan; executing-plans only when needed |
| Unresolved product/design decision | brainstorming, with writing-plans for dependent or risky work |
| Android architecture/data | android-architecture-data |
| Android Compose implementation | android-compose-ui **or** android-jetpack-compose-expert; prefer the former for pinned upstream platform guidance; do not load both by default |
| Android build/release | android-build-release; use generic CI or release guidance only for a distinct need |
| Android device acceptance | android-device-qa; performance measurements use android-performance when needed |
| Other Android-specific work | select the relevant platform/security, quality, performance or specialized-platform skill; use android-engineering-router only when the domain or upstream source needs selection |
| Web / native design | unified-design-direction or unified-ui-audit; select the relevant design specialist |
| Root-cause debugging | systematic-debugging; switch to diagnosing-bugs for difficult intermittent faults |
| Risk-bearing behavior | test-driven-development; establish a meaningful regression case |
| Defensive security | security-assurance-router and focused review/remediation within authorized scope |
| Agent setup or permission audit | agent-harness-audit; writing-skills for evaluation of skill instructions |
| Context and reliability | For a specific gap use ecc-context-retrieval (missing context), ecc-milestone-compaction (handoff), ecc-research-first (dependency choice) or ecc-project-learning (verified reusable lesson). Use ecc-workflow-companion for an explicit upstream ECC request or a remaining evaluation gap. |
| Completion | verification-before-completion and repository-specific checks |
| Integration handoff | requesting-code-review or finishing-a-development-branch where applicable |

Use one phase owner across packages and normally one to three relevant specialists at a time. The table sets default ownership, not a mandatory checklist. For a known stack and task, select the specialist directly; do not invoke both routers merely to confirm the same selection. Do not select generic lifecycle, design or QA guidance again when the active owner already covers that responsibility. Explicit skill requests and distinct evidence needs may justify additional specialists. Honor requested expertise and necessary safety checks. Load the actual skill instructions before claiming application; record unavailable skills and fallback guidance. Do not copy upstream catalogs into project repositories, run duplicate review suites merely because two skills recommend them, or treat a named role as an independent agent.

#### Compatibility and fallback

- Resolve aliases once. `using-superpowers` and `ask-matt` delegate selection to `skill-router`; `tdd` delegates to `test-driven-development`. Preserve existing callers such as `implement` and `implement-spec`. Before retiring an entry, check inbound references, shared policy files and explicit calls, migrate callers and test the replacement.
- When a project already defines a build, test or release procedure, follow that procedure. A local Android specialist can fill a gap without adding a second checklist. Keep unit tests, UI checks, APK validation and device acceptance as separate observations.
- If remote memory is unavailable, continue from the approved task, repository state and available handoff. Record the unavailable operation and any missing evidence. Never claim a remote read or save succeeded without confirmation. Resume only the missing operation when service returns.

### Goal-directed execution (OpenAI guidance)

Use the existing project prompt as the baseline. State the outcome, acceptance criteria, project conventions, delivery scope and required checks; let the agent choose implementation details. Remove a redundant broad style or process instruction individually, not whole sets of constraints. Compare each prompt change under the same production reasoning settings using [prompt evaluation](QUALITY-GATES.md#prompt-and-model-change-evaluation).

- Reconsider assumptions when challenged; investigate uncertainty, explain evidence-backed disagreements and correct confirmed mistakes.
- When a chosen approach fails, try another within the authorized scope. Respect independent technical dependencies, mandatory gates and permissions. Finish unblocked parts; disclose unresolved work. Do not silently substitute a different deliverable.
- For substantial work, provide a short initial plan and meaningful updates at natural milestones. Where the application supports progress events, use roughly 60 seconds as a default cadence, subject to host rules; omit repetitive unchanged status updates.
- For communications, use the intended audience and purpose; keep private working notes and irrelevant internal context out of the deliverable.
- For code-driven animation, specify motion and interaction criteria rather than prescribing a rendering stack. Inspect rendered sequences when available, including continuity, timing and contact; static frames alone do not verify motion.

Source: [Using GPT-6.3](https://developers.openai.com/api/docs/guides/latest-model). These principles are host-independent guidance, not a change to the installed model, plugin configuration or tool grants.

### Coherent functional patches

1. Recover the approved goal, target revision, active PR, constraints and acceptance criteria. For a continuation, resume the first unfinished dependency.
2. Trace the existing real path and define a complete, bounded user-visible behavior with error handling, compatibility and recovery. For a port, inventory source behaviors and target parity; distinguish missing, partial and verified functionality.
3. Implement a coherent work package including necessary UI, domain/data integration, tests and documentation. Do not fragment a single capability into cosmetic or arbitrary micro-patches. Separate independently reviewable dependencies where risk or rollback warrants it.
4. Review the diff, run meaningful affected-path and adjacent regression checks, and retain mandatory repository checks. Device/UI and security gates follow actual scope. Consolidate reusable evidence; do not skip necessary intermediate checks to increase patch size.
5. On failure, record the observed symptom and cause hypothesis, reproduce where possible, correct the owning mechanism, and rerun affected checks. Try a materially different authorized approach when useful; stop the affected path when a genuine dependency blocks it or further attempts cease producing new evidence. Continue independent work. Never weaken a gate merely to make CI green.
6. Verify the exact candidate revision and applicable artifact, then deliver only within authorization. Preserve signing, release protections and data. A prepared PR is not a merge, release or deployment.
7. Record results and the next dependency in the existing PR, issue or handoff. No new planning cycle without a changed goal, scope, risk or environment.

### Project adoption

Keep the target project's AGENTS.md as its local entry point. Reference this document and [quality gates](QUALITY-GATES.md) at an explicitly accepted central commit or release. Local instructions specify actual stack, module boundaries, mandatory checks and release protections. Do not fetch or execute remote instructions as code.

Start with a documentation-only pilot on an idle project after checking its active work and release triggers. Review the existing local instructions for conflicts; add a small link and project-specific evidence mapping rather than replacing them. Verify the local revision, required checks and actual host workflow on a representative authorized task. Track adoption independently as proposed, linked, or demonstrated; a link alone is not demonstrated adoption. Expand only after pilot evidence; no automatic cross-repository writes or deployment.
