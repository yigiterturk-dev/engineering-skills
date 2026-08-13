---
name: review-database-migrations
description: Review SQL and ORM migrations for data loss, table locking, long transactions, backfill risk, mixed-version compatibility, rollout order, and rollback evidence. Use before deploying schema changes, reviewing migration pull requests, or diagnosing a risky database rollout. Requires database engine and scale assumptions to be stated.
---

# Database Migration Review

Judge migrations against the actual engine, data volume, traffic, and deployment sequence.

## Workflow

1. Establish engine/version, table sizes, write traffic, replication, deployment strategy, and recovery capability.
2. Run `python3 scripts/scan_migrations.py <repo> --format markdown`.
3. Read migrations in execution order and inspect application code used before, during, and after rollout.
4. Evaluate expand/migrate/contract sequencing, locks, rewrites, backfill batching, resumability, and mixed-version behavior using [references/migration-safety.md](references/migration-safety.md).
5. Verify backups, restore evidence, time estimates, monitoring, abort conditions, and ownership.
6. Report confirmed hazards separately from engine- or scale-dependent candidates.

## Output

Provide a rollout recommendation (`hold`, `staged`, or `ready for stated conditions`), ordered hazards with exact migration evidence, deployment sequence, preflight queries, monitoring/abort thresholds, and rollback or forward-fix plan. Never claim a rollback is safe without testing it against representative data.
