---
name: harden-github-actions
description: Audit GitHub Actions workflows for excessive token permissions, mutable action references, expression injection, pull_request_target misuse, untrusted checkout, secret exposure, artifact trust, and release provenance. Use for CI security reviews, workflow hardening, or supply-chain preparation. Scanner findings require workflow-context confirmation.
---

# GitHub Actions Hardening

Treat workflows as privileged production code.

## Workflow

1. Map triggers, actors, repository trust boundaries, environments, secrets, artifacts, and release destinations.
2. Run `python3 scripts/scan_workflows.py <repo> --format markdown`.
3. Inspect every candidate in complete job context, including reusable workflows and called scripts.
4. Apply least privilege and trust rules from [references/actions-trust-model.md](references/actions-trust-model.md).
5. Trace fork pull requests, `pull_request_target`, checkout refs, expression expansion inside shell, caches, artifacts, OIDC, and release jobs.
6. If remediation is requested, preserve behavior and add a safe trigger test or workflow validation where possible.

## Output

For each confirmed issue include trigger, attacker-controlled input, granted authority, reachable consequence, evidence path/line, minimal fix, and verification. Distinguish mutable-version hygiene from exploitable trust-boundary failures.
