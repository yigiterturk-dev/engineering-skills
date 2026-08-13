---
name: map-repository-architecture
description: Produce an evidence-backed map of a repository's entrypoints, modules, services, data stores, external integrations, dependency directions, runtime boundaries, and validation commands. Use for onboarding, due diligence, handoffs, unfamiliar codebases, or before planning changes. Avoids inventing architecture from folder names.
---

# Repository Architecture Map

Explain how the system executes and where responsibilities live.

## Workflow

1. Read repository instructions, manifests, deployment files, and primary documentation.
2. Run `python3 scripts/map_architecture.py <repo> --format markdown` for structural evidence.
3. Find runtime entrypoints and trace three representative paths: startup, a core user journey, and an asynchronous or integration path.
4. Confirm module responsibilities and dependency directions from imports and calls, not names alone.
5. Map data ownership, external systems, trust boundaries, and quality gates with [references/architecture-evidence.md](references/architecture-evidence.md).
6. Mark inferred and unknown relationships explicitly.

## Output

Include an executive summary, system context, entrypoints, module table, request/data flows, external dependencies, validation commands, hotspots, and open questions. Prefer a small diagram only when it clarifies three or more relationships.
