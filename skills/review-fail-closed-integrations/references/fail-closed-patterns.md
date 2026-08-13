# Fail-closed patterns

## Authentication and secrets

- Reject requests when a required secret is absent before comparing credentials.
- Parse authorization schemes strictly; avoid substring or truthiness checks.
- Use constant-time comparison where secret material is compared directly.
- Keep privileged routes protected at the route itself even if middleware also applies.

## Webhooks and scheduled jobs

- Verify the signature over the exact raw body before parsing or acting.
- Validate timestamp tolerance and event identity to resist replay.
- Make side effects idempotent and record provider event IDs.
- Return a denial or safe retry when verification infrastructure fails.

## User-controlled actions

- Sign unsubscribe and destructive-action links; an email address alone is not authorization.
- Bind state-changing actions to an authenticated principal and intended resource.
- Allow redirect destinations only from a fixed allowlist or same-origin paths.

## Provider failures

- Treat missing configuration as an explicit unavailable state, not a development bypass.
- Avoid creating provider clients at module import when secrets may be unavailable during builds.
- Define timeouts, bounded retries, idempotency keys, and dead-letter handling.
- Redact tokens, signed URLs, passwords, and authorization headers from logs.

The presence of a pattern is not proof that the entire flow is safe. Trace middleware, helpers, and deployment configuration before closing a finding.
