# GitHub Actions trust model

- Default token permissions to read-only; grant narrowly per job.
- Pin third-party actions to immutable commit SHAs and document update ownership.
- Never place attacker-controlled expressions directly inside shell scripts.
- Treat `pull_request_target` as privileged; do not run or checkout untrusted pull-request code with secrets or write authority.
- Separate build artifacts from trusted release artifacts and verify provenance.
- Restrict OIDC subjects and environments; protect release approvals.

A version tag improves readability but remains mutable. Exploitability depends on trigger, attacker control, secrets, permissions, and reachable side effects.
