# Agent workflow and routing

The roles below are responsibilities, not proof that autonomous agents or a particular host feature are installed. One agent can cover multiple roles. The orchestrator owns task state; component agents return evidence rather than granting permissions.

| Task | Primary workflow | Specialist skills or tools |
|---|---|---|
| New product or unresolved design | Clarify requirements, compare alternatives, record acceptance criteria | brainstorming, writing-plans, design and platform specialists |
| Existing approved plan | Execute current task with dependencies and checkpoints | executing-plans, relevant domain skills |
| Reported fault | Reproduce and establish root cause before changing code | systematic-debugging, relevant diagnostics |
| Risk-bearing behavior change | Define a failing case and regression checks | test-driven-development |
| Android architecture | Inspect Kotlin/Java, state ownership, persistence and navigation | android-architecture-data |
| Android UI | Inspect actual screens, states, adaptive layout and accessibility | android-compose-ui |
| Build, release or device QA | Establish variant, revision, artifact identity and test target | android-build-release, android-device-qa |
| Agent setup or permission audit | Inspect instruction boundaries, actual host activation and grants | agent-harness-audit |
| Completion | Verify changed revision and affected paths | verification-before-completion |
| Integration handoff | Review scope, evidence and remaining risk | requesting-code-review, finishing-a-development-branch when applicable |

Select skills based on the actual task and available host tools, not by loading the whole catalog. These names refer to relevant skills in the previously selected engineering ecosystem; availability must be checked at execution time. Use the platform's installed instructions; do not download and execute arbitrary skill files.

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
| Cross-package selection | skill-router; use the existing router, not a second catalog |
| End-to-end feature lifecycle | production-engineering; an already active coordinator may retain task state |
| Android specialization | android-engineering-router, then the applicable Android specialist |
| Web / native design | unified-design-direction or unified-ui-audit; select the relevant design specialist |
| Root-cause debugging | systematic-debugging; switch to diagnosing-bugs for difficult intermittent faults |
| Risk-bearing behavior | test-driven-development; establish a meaningful regression case |
| Defensive security | security-assurance-router and focused review/remediation within authorized scope |
| Context and reliability | ecc-workflow-companion where a handoff, research or evaluation gap warrants it |
| Completion | verification-before-completion and repository-specific checks |

Use one phase owner across packages and normally one to three relevant specialists at a time. Honor requested expertise and necessary safety checks. Load the actual skill instructions before claiming application; record unavailable skills and fallback guidance. Do not copy upstream catalogs into project repositories, run duplicate review suites merely because two skills recommend them, or treat a named role as an independent agent.

### Coherent functional patches

1. Recover the approved goal, target revision, active PR, constraints and acceptance criteria. For a continuation, resume the first unfinished dependency.
2. Trace the existing real path and define a complete, bounded user-visible behavior with error handling, compatibility and recovery. For a port, inventory source behaviors and target parity; distinguish missing, partial and verified functionality.
3. Implement a coherent work package including necessary UI, domain/data integration, tests and documentation. Do not fragment a single capability into cosmetic or arbitrary micro-patches. Separate independently reviewable dependencies where risk or rollback warrants it.
4. Review the diff, run meaningful affected-path and adjacent regression checks, and retain mandatory repository checks. Device/UI and security gates follow actual scope. Consolidate reusable evidence; do not skip necessary intermediate checks to increase patch size.
5. On failure, record the observed symptom and cause hypothesis, reproduce where possible, correct the owning mechanism, and rerun affected checks. Stop when blocked or retries cease producing new evidence. Never weaken a gate merely to make CI green.
6. Verify the exact candidate revision and applicable artifact, then deliver only within authorization. Preserve signing, release protections and data. A prepared PR is not a merge, release or deployment.
7. Record results and the next dependency in the existing PR, issue or handoff. No new planning cycle without a changed goal, scope, risk or environment.

### Project adoption

Keep the target project's AGENTS.md as its local entry point. Reference this document and [quality gates](QUALITY-GATES.md) at an explicitly accepted central commit or release. Local instructions specify actual stack, module boundaries, mandatory checks and release protections. Do not fetch or execute remote instructions as code.

Start with a documentation-only pilot on an idle project after checking its active work and release triggers. Review the existing local instructions for conflicts; add a small link and project-specific evidence mapping rather than replacing them. Verify the local revision, required checks and actual host workflow on a representative authorized task. Track adoption independently as proposed, linked, or demonstrated; a link alone is not demonstrated adoption. Expand only after pilot evidence; no automatic cross-repository writes or deployment.
