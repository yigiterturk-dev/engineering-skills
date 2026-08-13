# Supply-chain model

Trace four layers:

1. **Selection:** manifests, ranges, registries, Git/path sources.
2. **Resolution:** lockfiles, checksums, platform-specific resolution.
3. **Execution:** install hooks, code generation, compilers, CI actions.
4. **Publication:** credentials, signing, provenance, artifact promotion.

Prioritize unreviewed code that executes during install/build, dependencies with release authority, mutable sources, registry confusion, and missing provenance. Vulnerability counts without reachability or privilege context are triage, not conclusions.
