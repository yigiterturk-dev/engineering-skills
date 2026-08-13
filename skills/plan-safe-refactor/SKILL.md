---
name: plan-safe-refactor
description: Plan behavior-preserving refactors by mapping callers, contracts, tests, data and deployment coupling, sequencing, observability, compatibility, and rollback checkpoints. Use when a refactor spans modules, APIs, schemas, or releases and needs a reviewable implementation plan. Do not implement unless explicitly requested.
---

# Safe Refactor Plan

Make risk visible before moving code.

## Workflow

1. State the behavior to preserve, intended improvement, exclusions, and release constraints.
2. Run `python3 scripts/map_change_surface.py <repo> <path-or-symbol> --format markdown`.
3. Trace callers, callees, public types, persisted data, configuration, jobs, tests, and deployment coupling.
4. Identify missing characterization tests before proposing structural changes.
5. Build independently verifiable stages using [references/refactor-sequencing.md](references/refactor-sequencing.md).
6. Attach validation, telemetry, compatibility, rollback, and cleanup criteria to every stage.

## Output

Deliver scope, invariants, change-surface evidence, risk register, prerequisite tests, ordered stages, per-stage checks, rollback points, and deferred cleanup. On planning-only requests, do not edit the repository.
