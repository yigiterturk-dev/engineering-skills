# Contributing

Thanks for helping make repository reviews more evidence-driven.

## Before opening a pull request

1. Keep each skill focused on one repeatable workflow.
2. Treat scanner findings as candidates unless the code can prove otherwise.
3. Never add live credentials, private repository excerpts, client names, or customer data to fixtures.
4. Use only the Python standard library for bundled helpers unless a dependency has a strong, documented reason.
5. Add or update a fixture and regression test for behavior changes.

## Validate locally

```bash
python3 -m unittest discover -s tests -v
for skill in skills/*; do python3 tests/validate_skill.py "$skill"; done
```

Skill frontmatter must contain only `name` and `description`. The directory name, frontmatter name, and `$skill-name` in `agents/openai.yaml` must agree.

## Good detection rules

A useful rule has a narrow failure hypothesis, a clear review message, a seeded positive fixture, and documented false-positive boundaries. Avoid broad keyword matches that produce noise without an actionable trust boundary.

## Reports and feature requests

Use the repository issue templates. Report security problems privately according to [SECURITY.md](SECURITY.md).
