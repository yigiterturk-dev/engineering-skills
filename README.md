# Engineering Skills

[![Engineering Skills — Evidence over adjectives](assets/social-preview.png)](https://github.com/moriana55/engineering-skills)

[![CI](https://github.com/moriana55/engineering-skills/actions/workflows/ci.yml/badge.svg)](https://github.com/moriana55/engineering-skills/actions/workflows/ci.yml)
[![GitHub Release](https://img.shields.io/github/v/release/moriana55/engineering-skills?color=06b6d4)](https://github.com/moriana55/engineering-skills/releases)
[![MIT License](https://img.shields.io/badge/license-MIT-0f172a.svg)](LICENSE)

Three evidence-first agent skills for the awkward part of software work: deciding whether a repository is ready, finding integrations that fail open, and presenting engineering work without inflated claims.

Each skill includes a focused workflow, reference material, a dependency-free Python scanner, and automated fixture tests. The scanners collect review candidates; they do not pretend to replace engineering judgment.

## Skills

| Skill | Use it to | Deterministic helper |
| --- | --- | --- |
| [`audit-production-readiness`](skills/audit-production-readiness) | Separate verified release evidence from blockers and runtime unknowns | `audit_repo.py` |
| [`review-fail-closed-integrations`](skills/review-fail-closed-integrations) | Review secrets, webhooks, cron jobs, unsubscribe flows, and provider failures | `scan_integrations.py` |
| [`build-portfolio-evidence-pack`](skills/build-portfolio-evidence-pack) | Turn repository facts into a credible README or case study | `collect_evidence.py` |

## Install

Clone the repository, then copy the skill you want into your Codex skills directory:

```bash
git clone https://github.com/moriana55/engineering-skills.git
mkdir -p ~/.codex/skills
cp -R engineering-skills/skills/audit-production-readiness ~/.codex/skills/
```

Start a new Codex session and invoke it directly:

```text
Use $audit-production-readiness to audit this repository before release.
```

The other skill names work the same way. You can also point the bundled scripts at a repository without installing a skill:

```bash
python3 skills/review-fail-closed-integrations/scripts/scan_integrations.py ../my-app
```

See [examples](examples/README.md) for representative reports from all three helpers.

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
