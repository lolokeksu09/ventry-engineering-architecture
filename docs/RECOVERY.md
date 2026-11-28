# Recovery

Identify persistent data and ownership: task state, memory, configuration, artifact metadata and secrets in their authorized stores. Define RPO/RTO from business requirements, not arbitrary numbers.

Test restore on an isolated environment with synthetic data; verify integrity, access isolation and that partially completed jobs reconcile without duplicate mutations. Use pinned previous revisions for rollback, preserve evidence and mark affected integrations degraded until verified. Cancel or drain workers before changes; never overwrite production or rotate secrets without authorization.

See [security](../SECURITY.md), [orchestration](ORCHESTRATION.md) and [quality gates](QUALITY-GATES.md).
