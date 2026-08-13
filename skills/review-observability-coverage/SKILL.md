---
name: review-observability-coverage
description: Map logs, metrics, traces, health checks, error reporting, alert rules, correlation IDs, and operational runbooks against critical user journeys and failure modes. Use when asked whether an application is observable, where operational blind spots exist, or what telemetry a launch needs. Repository evidence cannot prove alert delivery.
---

# Observability Coverage Review

Start from operator questions and critical journeys, not telemetry vendor names.

## Workflow

1. List critical journeys, dependencies, SLOs, on-call ownership, and costly failure modes.
2. Run `python3 scripts/scan_observability.py <repo> --format markdown`.
3. Trace representative success, validation failure, dependency failure, timeout, retry, and background-job paths.
4. Map signals to detection, diagnosis, and response using [references/coverage-model.md](references/coverage-model.md).
5. Inspect redaction, cardinality, sampling, correlation, health semantics, alert routing, and runbooks.
6. Mark runtime dashboards and alert delivery unknown until current evidence is supplied.

## Output

Provide a journey-by-signal matrix, confirmed blind spots, privacy/cardinality risks, runtime unknowns, and prioritized instrumentation or alert changes with acceptance criteria. Do not recommend logging sensitive payloads.
