---
name: review-fail-closed-integrations
description: Review secrets, webhooks, cron routes, admin endpoints, unsubscribe flows, and third-party provider integrations for fail-open behavior and unsafe degradation. Use when asked to security-review integrations, find auth bypasses caused by missing environment variables, inspect webhook or cron protection, or verify that provider failures deny access safely. Produces heuristic findings that require source-context confirmation.
---

# Fail-Closed Integration Review

Find places where missing configuration, invalid input, or provider failure accidentally grants access or performs a sensitive action.

## Workflow

1. Map trust boundaries: callers, routes, secrets, signatures, sessions, queues, and external providers.
2. Run `python3 scripts/scan_integrations.py <repo> --format markdown`.
3. Open every reported line and trace the complete control flow. Dismiss false positives explicitly.
4. Search manually for equivalent patterns the scanner cannot prove: middleware coverage, indirect auth helpers, signature verification order, replay protection, idempotency, and retry behavior.
5. Compare confirmed behavior with [references/fail-closed-patterns.md](references/fail-closed-patterns.md).
6. Rank confirmed findings by exploitability and impact. Keep heuristic confidence separate from security severity.
7. If fixes are requested, add regression tests for missing, malformed, expired, replayed, and provider-error cases.

## Output Contract

For each finding include:

- severity and confidence;
- boundary and failure condition;
- exact file and line evidence;
- reachable consequence;
- why existing guards do or do not fail closed;
- minimal remediation and a regression test.

Label unverified scanner matches as candidates, not vulnerabilities. Do not expose secret values in output. On a review-only request, do not edit code.

## Scanner

```bash
python3 scripts/scan_integrations.py /path/to/repository --format markdown
python3 scripts/scan_integrations.py /path/to/repository --format json
```
