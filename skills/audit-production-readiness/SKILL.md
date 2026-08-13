---
name: audit-production-readiness
description: Audit a software repository for release-readiness evidence, including documentation, reproducible setup, tests, CI, secrets hygiene, operational safeguards, and rollback clues. Use when asked whether a repository is production ready, launch ready, safe to ship, missing release essentials, or needs an evidence-backed readiness report. Do not use to certify security or compliance.
---

# Production Readiness Audit

Assess what the repository proves. Do not turn missing evidence into optimistic assumptions.

## Workflow

1. Read repository instructions and identify the application type, deployment target, and stated release scope.
2. Run `python3 scripts/audit_repo.py <repo> --format markdown` from this skill directory.
3. Inspect the files behind every automated check. The scanner is triage, not a verdict.
4. Run the repository's documented test, lint, type-check, and build commands when safe and relevant. Record the exact commands and results.
5. Check high-risk paths manually: authentication, data migrations, background jobs, webhooks, secrets, error handling, health checks, backup/restore, monitoring, and rollback.
6. Classify each item as `verified`, `missing`, `unknown`, or `not applicable` using [references/readiness-model.md](references/readiness-model.md).
7. Report blockers first, then important gaps, then verified strengths. Separate repository evidence from runtime or infrastructure unknowns.

## Output Contract

Include:

- scope and environment assumptions;
- release recommendation: `hold`, `conditional`, or `ready for the stated scope`;
- blocker table with evidence paths and consequences;
- verification table with commands and outcomes;
- unknowns requiring owner or runtime confirmation;
- smallest useful next actions.

Never say a system is secure, compliant, or production ready solely because the scanner passes. On an audit-only request, do not modify the repository.

## Scanner

```bash
python3 scripts/audit_repo.py /path/to/repository --format markdown
python3 scripts/audit_repo.py /path/to/repository --format json
```

The scanner uses only the Python standard library and never writes to the target repository.
