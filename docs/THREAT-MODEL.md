# Threat model

| Boundary | Threat | Planned control | Negative evidence |
|---|---|---|---|
| Client → gateway | Forged identity or cross-project access | Scope and resource authorization, deny by default | Wrong token/project denied |
| Agent → tool | Prompt injection, unsafe mutation | Explicit permissions, validate tool/target | Untrusted content cannot grant write |
| Worker → host | Escape, traversal, resource abuse | Sandbox, limits, validated paths | Disallowed mount/path and timeout |
| Browser → network | SSRF, unsafe redirects | Egress policy and validated destination | Blocked internal/redirect target |
| Engine → artifact/log | Secrets or customer leakage | Redaction, isolation, TTL | Synthetic secret not published |
| Supply chain | Compromised dependency or update | Pin versions, review licenses/advisories, scan | Known vulnerable fixture rejected |
| Delivery | Wrong revision or signing artifact | CI/revision/digest and release controls | Mismatched artifact blocked |

These are proposed controls, not security test results. Test with safe fixtures and documented authority. See [SECURITY.md](../SECURITY.md).
