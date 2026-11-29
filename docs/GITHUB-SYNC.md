# GitHub Sync and integration evidence

The daily Pages workflow collects public metadata for catalog/project repositories and builds the exact triggering main revision. It uses a read-only workflow token exclusively on api.github.com, never sends tokens to the browser or Pages history endpoint, disallows redirects and checks public repository identity before accessing related resources. No issue bodies, commit messages, author data, raw API payloads or credentials are persisted. Public release tag, branch and timestamps are bounded. The dashboard renders text with DOM textContent and validated GitHub links.

## Observation scope
- All public catalog repositories: availability/archive, branch, update/push dates, combined open issue/PR count, license metadata, latest stable release.
- Owned engineering/project repositories: default-branch HEAD, up to 5 recent branch CI runs, up to 5 PRs and 5 issues from a bounded sample. A sample is not a complete list or exact issue count.
- Failed, denied and rate-limited requests are unknown, not zero or success. No release response may mean no stable release or no access. No automated change of registry statuses.
- Published history retains up to 14 daily aggregate snapshots. Previous public history is untrusted; only bounded numeric summaries and timestamps survive. A missing prior snapshot starts fresh. This is not a real-time monitor or per-repository full historical time series.
- Freshness: collected_at is collection time, not deployment time; the UI displays it in UTC.

## Evidence
The independent [integration evidence register](../registry/integration-evidence.json) starts empty. Add a record only after actual acceptance checks: engine ID, exact 40-character commit SHA, UTC timestamp, gate, PASS/FAIL/NOT RUN and a public GitHub evidence URL. Do not copy private logs; the reviewer verifies the link and claim before promoting the architecture registry. Public CI observations and evidence records have different meanings.

## Verification
Offline unit tests exercise public allowlisting, private/mismatch rejection, partial errors, URL validation, history and evidence. Browser tests exercise integration cards in both absent-snapshot and populated synthetic-snapshot states; fixture content is never deployed. The first live collection and Pages deployment are separate gates; public metadata does not establish runtime engine availability. Requests are bounded to 200 unique repos, 4 workers and timeouts. The workflow token may have restricted cross-repository access; inaccessible fields remain unverified. No paid API or VDS service is needed.

## CI efficiency observations
For each sampled completed default-branch run, query its exact numbered attempt's jobs endpoint (at most five additional calls per extended repository, max 100 jobs per attempt). Require complete count, unique job IDs, matching run/attempt, completed status and valid bounded intervals. Ignore explicitly skipped jobs. Publish only aggregate wall seconds (earliest active job start through latest active job end), summed active runner seconds, active job count, longest job duration, workflow numeric ID, allowed event and attempt. Never publish job names, step names, raw payloads, logs, artifacts or tokens. Partial or denied observations remain unknown. The quality panel displays timing and observed deltas to an older successful sample of the same workflow/event. This is not a controlled benchmark, true dependency-DAG critical path, queue time, cache-hit measurement or acceptance gate. Existing daily schedule remains unchanged.
