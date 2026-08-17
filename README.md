# Engineering Skills

[![Engineering Skills — Evidence over adjectives](assets/social-preview.png)](https://github.com/yigiterturk-dev/engineering-skills)

[![CI](https://github.com/yigiterturk-dev/engineering-skills/actions/workflows/ci.yml/badge.svg)](https://github.com/yigiterturk-dev/engineering-skills/actions/workflows/ci.yml)
[![GitHub Release](https://img.shields.io/github/v/release/yigiterturk-dev/engineering-skills?color=06b6d4)](https://github.com/yigiterturk-dev/engineering-skills/releases)
[![MIT License](https://img.shields.io/badge/license-MIT-0f172a.svg)](LICENSE)

Fourteen evidence-first agent skills for reviewing, understanding, shipping, operating, and presenting software repositories without hand-wavy conclusions.

Each skill includes a focused workflow, reference material, a dependency-free Python scanner, and automated fixture tests. The scanners collect review candidates; they do not pretend to replace engineering judgment.

## Skills

### Security and trust boundaries

| Skill | Use it to | Deterministic helper |
| --- | --- | --- |
| [`review-fail-closed-integrations`](skills/review-fail-closed-integrations) | Review secrets, webhooks, cron jobs, unsubscribe flows, and provider failures | `scan_integrations.py` |
| [`harden-github-actions`](skills/harden-github-actions) | Trace unsafe workflow permissions, triggers, expressions, and mutable actions | `scan_workflows.py` |
| [`audit-dependency-supply-chain`](skills/audit-dependency-supply-chain) | Review lockfiles, install hooks, mutable sources, and build provenance | `audit_dependencies.py` |
| [`audit-multi-tenant-isolation`](skills/audit-multi-tenant-isolation) | Trace tenant context across queries, caches, jobs, storage, and admin paths | `scan_tenant_boundaries.py` |
| [`review-ai-tool-boundaries`](skills/review-ai-tool-boundaries) | Review prompt injection, tool authority, egress, memory, and confirmation gaps | `scan_ai_boundaries.py` |

### Delivery and operations

| Skill | Use it to | Deterministic helper |
| --- | --- | --- |
| [`audit-production-readiness`](skills/audit-production-readiness) | Separate verified release evidence from blockers and runtime unknowns | `audit_repo.py` |
| [`review-database-migrations`](skills/review-database-migrations) | Review migration locks, data loss, backfills, compatibility, and rollback | `scan_migrations.py` |
| [`review-observability-coverage`](skills/review-observability-coverage) | Map logs, metrics, traces, health checks, alerts, and blind spots | `scan_observability.py` |
| [`build-incident-handoff`](skills/build-incident-handoff) | Turn incident evidence into a factual operator handoff and timeline | `build_timeline.py` |

### Understanding and change

| Skill | Use it to | Deterministic helper |
| --- | --- | --- |
| [`audit-api-contracts`](skills/audit-api-contracts) | Inventory endpoints and review validation, errors, auth, and compatibility | `audit_api.py` |
| [`map-repository-architecture`](skills/map-repository-architecture) | Map entrypoints, modules, deployment evidence, and runtime boundaries | `map_architecture.py` |
| [`plan-safe-refactor`](skills/plan-safe-refactor) | Map callers, tests, invariants, rollout stages, and rollback points | `map_change_surface.py` |
| [`prepare-bug-reproduction`](skills/prepare-bug-reproduction) | Build a minimal, deterministic, privacy-safe reproduction kit | `collect_repro_context.py` |
| [`build-portfolio-evidence-pack`](skills/build-portfolio-evidence-pack) | Turn repository facts into a credible README or case study | `collect_evidence.py` |

## Install

Clone the repository, then copy the skill you want into your Codex skills directory:

```bash
git clone https://github.com/yigiterturk-dev/engineering-skills.git
cd engineering-skills
python3 scripts/install_skills.py audit-production-readiness
```

Or install the complete collection:

```bash
python3 scripts/install_skills.py --all
```

The installer reads only this local clone, refuses to overwrite existing skills unless `--force` is provided, and supports `--dry-run`, `--list`, and a custom `--destination`.

Start a new Codex session and invoke it directly:

```text
Use $audit-production-readiness to audit this repository before release.
```

The other skill names work the same way. You can also point the bundled scripts at a repository without installing a skill:

```bash
python3 skills/review-fail-closed-integrations/scripts/scan_integrations.py ../my-app
```

See [examples](examples/README.md) for representative reports from selected helpers.

## Design principles

- Evidence beats adjectives.
- Static scans produce candidates, not security verdicts.
- Missing repository evidence stays unknown until verified.
- Commercial, client, and private material must pass an ownership gate before publication.
- Audit-only requests remain read-only.

## Development

The project has no runtime dependencies. Run the complete suite with:

```bash
python3 -m unittest discover -s tests -v
for skill in skills/*; do python3 tests/validate_skill.py "$skill"; done
```

Contributions are welcome. Start with [CONTRIBUTING.md](CONTRIBUTING.md); new detection rules should include a focused fixture and regression test.

## Limitations

These skills cannot prove deployed cloud configuration, runtime secrets, backups, alert delivery, compliance, or system security from source code alone. Confirm high-impact findings in context and use independent review for critical systems.

## License

[MIT](LICENSE)

If these skills save you review time, a star helps other engineers find the project.
