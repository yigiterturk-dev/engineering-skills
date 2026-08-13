---
name: audit-multi-tenant-isolation
description: Trace tenant identity and authorization across HTTP handlers, services, database queries, object storage, caches, queues, exports, search, background jobs, and administrative paths. Use to review SaaS tenant isolation, IDOR risk, row-level security, or cross-tenant data exposure. Scanner matches require end-to-end confirmation.
---

# Multi-Tenant Isolation Audit

Prove tenant context is derived from a trusted principal and enforced at every data boundary.

## Workflow

1. Define tenant, user, membership, role, support/admin, and machine identities.
2. Run `python3 scripts/scan_tenant_boundaries.py <repo> --format markdown`.
3. Select representative read, write, list, export, upload, search, cache, job, and admin flows.
4. Trace tenant identity from authentication to every query and side effect.
5. Check direct-object access, composite uniqueness, cache keys, storage prefixes, queue payloads, RLS/session context, and privileged bypasses using [references/isolation-model.md](references/isolation-model.md).
6. Test two-tenant negative cases when authorized.

## Output

Provide an identity model, boundary matrix, confirmed isolation gaps, candidate hotspots, database-policy evidence, negative-test coverage, admin/support risks, and remediation priorities. Never report a route as vulnerable from a missing keyword alone.
