---
name: audit-dependency-supply-chain
description: Audit dependency manifests, lockfiles, install hooks, Git dependencies, registry configuration, build inputs, update automation, and provenance evidence for reproducibility and compromise risk. Use for dependency hygiene, release preparation, or software supply-chain reviews. Does not replace vulnerability database scanning.
---

# Dependency Supply-Chain Audit

Trace what can enter the build and who can change it.

## Workflow

1. Identify ecosystems, package managers, registries, build services, release artifacts, and trust owners.
2. Run `python3 scripts/audit_dependencies.py <repo> --format markdown`.
3. Verify manifest/lockfile agreement, deterministic install commands, Git/path dependencies, lifecycle scripts, registry overrides, and generated artifacts.
4. Review update automation, review gates, provenance, signing, and release permissions using [references/supply-chain-model.md](references/supply-chain-model.md).
5. Use native audit tools when available, recording database time and command output.
6. Prioritize reachable and privileged dependencies over raw package counts.

## Output

Separate reproducibility gaps, compromise paths, known-vulnerability evidence, and unknowns. Include affected build stage, evidence, consequence, recommended control, and verification command. Never equate a clean vulnerability scan with a safe supply chain.
