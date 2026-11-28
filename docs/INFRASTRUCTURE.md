# Infrastructure

Target topology: protected gateway, policy and memory in persistent services; isolated on-demand workers for browser, Android emulator, LSP, design and builds; separate artifacts/evidence storage with TTL; private network between trusted components.

Do not deploy all candidates together. Establish actual CPU/RAM/disk, virtualization and network limits in private operational records. Android emulator needs compatible acceleration or separate runner; verify before adopting. Use per-worker quotas, limited mounts and egress, health probes, cleanup, backups and recovery. No host paths, credentials, private endpoints or provider-specific live configuration in this repository.

See [cost model](COST-MODEL.md), [security](../SECURITY.md) and [recovery](RECOVERY.md).
