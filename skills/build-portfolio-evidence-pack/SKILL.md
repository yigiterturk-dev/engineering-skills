---
name: build-portfolio-evidence-pack
description: Turn a software repository into an honest, recruiter-friendly portfolio evidence pack using verified repository facts, test results, architecture clues, screenshots, and explicit claim boundaries. Use when asked to improve a GitHub project README, create a case study, prepare a repository for a portfolio, or replace inflated claims with evidence. Includes a privacy and ownership gate before publication.
---

# Portfolio Evidence Pack

Build a credible case study from what can be demonstrated, not from marketing guesses.

## Workflow

1. Establish ownership and publication scope before drafting. Do not expose client code, commercial logic, credentials, private URLs, customer data, or internal metrics.
2. Run `python3 scripts/collect_evidence.py <repo> --format markdown`.
3. Read the primary application paths and existing documentation. Identify the user problem, the author's contribution, architecture, and meaningful engineering decisions.
4. Run documented checks where safe. Treat test counts, performance numbers, and deployment status as verified only when reproduced or backed by current evidence.
5. Inspect screenshots or the running interface when available. Do not call an interface polished without visual evidence.
6. Apply [references/claim-boundaries.md](references/claim-boundaries.md) to every important claim.
7. Draft with [assets/showcase-audit-template.md](assets/showcase-audit-template.md), adapting sections to the project rather than filling space.
8. Re-scan the draft for secrets, private names, unsupported numbers, dead links, and claims that imply production use.

## Output Contract

Deliver:

- concise repository positioning;
- verified feature and architecture evidence;
- reproducible setup and validation commands;
- honest limitations and current status;
- recommended screenshots or diagrams still needed;
- a publication checklist that distinguishes safe-to-publish from owner-confirmation items.

Never change repository visibility, publish code, or push a draft without explicit authorization. On a review-only request, return recommendations without editing.

## Collector

```bash
python3 scripts/collect_evidence.py /path/to/repository --format markdown
python3 scripts/collect_evidence.py /path/to/repository --format json
```
