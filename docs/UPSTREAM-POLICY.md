# Upstream policy

Maintain URLs in the registry and catalog; validate availability separately from integration readiness. Before adoption pin a tag/commit/digest, review component-specific licenses and dependencies, check security advisories, inspect the actual API, compare alternatives, run positive and negative fixtures and document rollback.

The upstream workflow checks only public repository metadata and reports unavailable or archived repositories; it does not install code, change registry statuses, or certify licenses. References to repository subdirectories require separate path verification. Update via reviewed PR and applicable CI; no auto-merge of unverified dependency changes.
