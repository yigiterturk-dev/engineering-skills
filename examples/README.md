# Example reports

The helpers are intentionally deterministic: the same repository state produces the same inventory. Their output is evidence for an agent or reviewer to investigate, not a final verdict.

## Production readiness

```bash
python3 skills/audit-production-readiness/scripts/audit_repo.py tests/fixtures/healthy-node
```

```text
| Area             | State    | Evidence                    |
| ---------------- | -------- | --------------------------- |
| Documentation    | verified | README.md                   |
| Automation       | verified | .github/workflows           |
| Reproducibility  | verified | package-lock.json           |
| Quality gates    | verified | package.json#scripts.test   |
| Operations       | verified | RUNBOOK.md                  |

Verified: 11 · Missing: 0 · Unknown: 1
```

The remaining unknown is deliberate: a fixture outside its own Git repository cannot prove whether runtime `.env` files are tracked.

## Fail-closed integrations

```bash
python3 skills/review-fail-closed-integrations/scripts/scan_integrations.py tests/fixtures/risky-integration
```

```text
HIGH · secret-default
Evidence: app/api/webhook/route.ts:1
Candidate: Secret or privileged configuration appears to have a non-empty fallback.

HIGH · unsigned-unsubscribe
Evidence: app/api/unsubscribe/route.ts:2
Candidate: Sensitive link appears to identify its target with an unsigned query value.
```

The skill requires an agent to trace complete control flow before calling either candidate a vulnerability.

## Portfolio evidence

```bash
python3 skills/build-portfolio-evidence-pack/scripts/collect_evidence.py tests/fixtures/healthy-node
```

```text
Project: healthy-fixture
Environment template: .env.example
Declared dependencies: 1

Source files: 2
Test files: 1
Workflow files: 1
```

The collector never invents production status, ownership, performance, or user metrics.

## GitHub Actions trust boundaries

```bash
python3 skills/harden-github-actions/scripts/scan_workflows.py tests/fixtures/risky-system
```

The seeded fixture demonstrates four separate review candidates: repository-wide write permission, a privileged `pull_request_target` trigger, a mutable action reference, and event data expanded into a shell command. Exploitability still depends on the complete job and repository configuration.

## Multi-tenant isolation

```bash
python3 skills/audit-multi-tenant-isolation/scripts/scan_tenant_boundaries.py ../my-saas
```

The helper inventories data access and flags locations without a nearby tenant marker. The skill then requires end-to-end tracing through authentication, repositories, row-level security, caches, storage, and jobs before reporting an isolation gap.

## AI tool boundaries

```bash
python3 skills/review-ai-tool-boundaries/scripts/scan_ai_boundaries.py ../my-agent
```

The report maps model calls, tool definitions, possible side effects, durable memory, and dynamic execution. It does not attempt prompt-injection testing against live systems or execute tool side effects.
