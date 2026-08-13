---
name: audit-api-contracts
description: Inventory HTTP and RPC endpoints and review their request validation, response contracts, authentication, error semantics, versioning, and compatibility evidence. Use when asked to audit an API, compare routes with OpenAPI, find undocumented endpoints, assess breaking-change risk, or prepare an API contract report. Does not infer runtime behavior from route names alone.
---

# API Contract Audit

Review the API as a public boundary, not as a collection of handler files.

## Workflow

1. Identify consumers, transport, versioning policy, generated clients, and authoritative contract sources.
2. Run `python3 scripts/audit_api.py <repo> --format markdown` for a route and specification inventory.
3. Trace each material endpoint through routing, middleware, validation, authorization, business logic, serialization, and errors.
4. Compare implementation with OpenAPI, schemas, SDK types, tests, examples, and deployed-version evidence.
5. Classify mismatches with [references/contract-model.md](references/contract-model.md).
6. Run contract or integration tests when safe. Record commands and exact results.
7. Report breaking risks first, then documentation drift and unknowns.

## Output

Include endpoint, consumers, request/response evidence, auth boundary, error behavior, compatibility risk, confidence, and smallest verification or remediation step. Treat scanner results as inventory candidates. On audit-only requests, do not edit code.
