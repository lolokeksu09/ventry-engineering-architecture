# Engine integration contract

This is a target contract for future implementation, not a claim that the current gateway exposes these fields or APIs.

## Evaluation before integration
For each engine record: capability and owner; upstream repository; pinned revision and artifact digest where applicable; license obligations; security advisory review; alternative/overlap; dependency/runtime requirements; supported transport (MCP/API/CLI/CI/reference only); input/output contract; permission and data scope; resource and external API budget; test fixture; rollback.

Choose the least complex implementation that satisfies the acceptance criteria. A CI tool does not need a permanent MCP server. A library or reference project does not become an agent. Keep heavy workers on demand; never install all candidates together.

## Proposed adapter lifecycle
| Concern | Required behavior |
|---|---|
| Registration | Stable unique engine and tool identity; explicit capabilities and version |
| Discovery | Expose only tools authorized for the current identity/project |
| Validation | Reject invalid schemas, disallowed targets, unsupported operations and oversize inputs |
| Invocation | Correlate request, task, engine version and project; enforce deadline and resource limits |
| Results | Structured success/error; artifact reference and digest when relevant; no raw secrets |
| Failure | Distinguish invalid input, denial, unavailable service, timeout and execution failure |
| Cancellation | Stop or safely detach approved work; expose state and cleanup |
| Mutations | Require authorization; use idempotency/recovery for retryable side effects |
| Operations | Health checks, bounded logs, version pinning, upgrade/rollback procedure |

The exact schema and transport mapping must be designed against the real gateway and upstream version. Do not invent implemented endpoints.

## Required proof
Run a real positive fixture and a denied/invalid fixture. For asynchronous workers test cancellation, retry and recovery. Confirm resource budgets in the intended environment, not only local development. Check that results belong to the requested project and cannot leak across projects. Record actual observed outputs, sanitized evidence, revision and environment. Follow [QUALITY-GATES.md](QUALITY-GATES.md).

## Status lifecycle
proposed → evaluated → integrated → verified → production-ready. 
Evaluated requires documented comparison and compatibility; integrated requires code/config; verified requires real positive/negative evidence; production-ready additionally requires deployment, recovery, security and operational checks. A failed gate does not promote status. Defer or reject candidates with a documented reason. The README is the canonical candidate catalog.
