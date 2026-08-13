---
name: prepare-bug-reproduction
description: Turn an incomplete bug report and repository into a minimal, deterministic, privacy-safe reproduction with environment facts, exact steps, expected and actual behavior, evidence, and a regression-test target. Use for flaky bugs, issue triage, maintainer reports, or vendor escalation. Does not upload private logs or code.
---

# Bug Reproduction Kit

Reduce uncertainty before attempting a fix.

## Workflow

1. Preserve the original symptom, timestamp, impact, and reporter context without treating the reported cause as fact.
2. Run `python3 scripts/collect_repro_context.py <repo> --format markdown`.
3. Establish the smallest environment matrix likely to change behavior.
4. Reproduce with exact commands; vary one factor at a time and record negative results.
5. Minimize inputs while preserving the failure. Redact with [references/reproduction-standard.md](references/reproduction-standard.md).
6. Identify the nearest deterministic regression-test boundary.
7. If the failure cannot be reproduced, report tested conditions and missing evidence rather than guessing.

## Output

Include summary, impact, environment, prerequisites, numbered steps, expected/actual behavior, reproducibility rate, sanitized evidence, tested variations, suspected boundary with confidence, and regression-test target.
