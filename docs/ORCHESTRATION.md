# Orchestration

Target state; no backend implemented here. A coordinator owns task ID, project, authorization scope, dependencies, attempt count, deadline, budget, state and evidence. Workers receive only task-specific capabilities.

States: queued → running → verifying → succeeded / failed / cancelled. Retry only classified transient failures with bounded attempts; mutations require idempotency or reconciliation. Failed acceptance returns to a bounded repair step. Cancellation stops new work and cleans up resources. Durable recovery must not replay non-idempotent effects blindly.

Start with the existing gateway and task tracking; add OpenHands and evaluate LangGraph/Temporal only after a real durability or coordination gap. Model provider access and budget are separate prerequisites. See [integration contract](INTEGRATION.md) and [recovery](RECOVERY.md).
