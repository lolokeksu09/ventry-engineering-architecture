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
