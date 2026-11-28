# Contributing to Ventry Engineering architecture

Read [AGENTS.md](AGENTS.md) before making changes. This repository documents the system; implementation belongs in the responsible component repository.

## Changes
- For a new candidate, add its upstream URL, role, alternative, evidence, status and decision rationale to the README catalog. A catalog entry does not authorize installation.
- For an integration, link a reproducible evidence record from the responsible repository after reviewing [the contract](docs/INTEGRATION.md). Record the version and revision; redact sensitive evidence.
- For a changed design decision, update [DECISIONS.md](docs/DECISIONS.md) and the affected canonical README sections. Avoid repeating the complete architecture across documents.
- For substantial changes, use an issue and focused PR when authorized. Record scope, acceptance criteria, risk, verification and rollback. Use the PR template. Preserve concurrent changes; never force-push shared branches.

## Documentation checks
Check relative links against tracked paths, check Markdown fences and Mermaid syntax, review the diff for stale claims and secrets, and confirm the exact committed revision. External link availability and diagram rendering are separate checks; report them as NOT RUN if not exercised. Do not demand Android builds for documentation-only changes.

Use clear commit prefixes such as docs: or fix: and describe the actual change. Do not include private operational data in issues or PRs. See [SECURITY.md](SECURITY.md).
