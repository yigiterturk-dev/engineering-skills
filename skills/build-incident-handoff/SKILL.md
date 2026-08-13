---
name: build-incident-handoff
description: Convert incident notes, logs, alerts, changes, and operator updates into a factual privacy-safe handoff containing current impact, timeline, hypotheses, actions, owners, risks, and next checkpoints. Use during shift changes, escalation, incident commander transfer, or post-incident evidence cleanup. Avoids blame and unsupported root-cause claims.
---

# Incident Handoff Pack

Preserve operational continuity without turning hypotheses into facts.

## Workflow

1. Confirm incident scope, current commander, severity convention, affected users, and handoff audience.
2. Run `python3 scripts/build_timeline.py <notes-file> --format markdown` when timestamped text is available.
3. Separate observed facts, changes, actions, results, hypotheses, and unknowns using [references/incident-evidence.md](references/incident-evidence.md).
4. Redact credentials, customer data, personal information, and sensitive infrastructure details.
5. Reconcile conflicting timestamps and state the clock/timezone.
6. Use [assets/handoff-template.md](assets/handoff-template.md) and put current state before historical detail.

## Output

Include current impact, user-visible state, mitigations in effect, timeline, evidence-backed hypotheses, actions already attempted and outcomes, active risks, owners, access prerequisites, next checkpoints, and explicit transfer acceptance. Never declare root cause during an active incident without conclusive evidence.
