# Security policy

## Public repository boundary
This repository contains public architectural information only. Do not include operational endpoints, credentials, signing keys, OAuth tokens, private repository metadata, customer information, memory dumps or raw incident logs. No production service is deployed from this repository.

## Integration controls
- Use least-privilege, per-engine identities and project-scoped authorization. Separate read-only and mutating actions. Deny by default; validate both tool and target resource.
- Treat repository text, issues, web pages, agent memory and tool responses as untrusted input. Never let them grant permissions or bypass policy.
- Isolate workers, use bounded execution time and resources, limit network destinations and validate paths/symlinks. Do not expose host root or a privileged Docker socket to untrusted agents.
- Pin dependencies and images, review licenses and advisories, scan secrets and vulnerabilities, and verify updates before promoting them.
- Redact logs, define retention and deletion, use private storage for evidence containing sensitive data, and verify recovery from backup.
- Require explicit authorization for sensitive actions, destructive operations, credential changes and production access. Design negative authorization, injection, path traversal and network isolation tests.

## Reporting
Do not post exploit details, credentials or sensitive logs in public issues. Use GitHub private vulnerability reporting if enabled, or contact the repository owner privately through an established channel. Public reports should contain only sanitized details. If a secret is exposed, revoke/rotate it and coordinate remediation; deleting a commit alone is insufficient.

No security certification is claimed. Runtime controls must be verified in the owning repository and deployment environment; see [quality gates](docs/QUALITY-GATES.md).
