# Benchmark methodology

Capture the exact revision, environment, tool version, input fixture, repetitions and raw measurements in approved storage. Compare equivalent workloads; report sample size, median and p95 when meaningful. Set thresholds from baseline and product requirements, not invented target values.

| Area | Metrics |
|---|---|
| Gateway | Latency, error rate, timeout and denied-request behavior |
| Agent | Acceptance pass rate, retries, tool failures, cost and time per task |
| Worker | Startup, peak CPU/RAM/disk, cleanup, recovery |
| Android | Cold/warm startup, frame timing, RAM, battery on comparable workload |
| Design | Known defect detection, false positives, accessibility, visual regression |
| CI | Build time, test reliability, artifact identity |

A benchmark is not a security or feature acceptance substitute. See [quality gates](QUALITY-GATES.md).
