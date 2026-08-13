# Readiness model

## Evidence states

- **Verified**: observed in source, configuration, command output, or runtime evidence during this audit.
- **Missing**: required for the stated release scope and confirmed absent or failing.
- **Unknown**: cannot be determined from available repository evidence.
- **Not applicable**: excluded with a reason tied to the stated scope.

## Recommendation

- **Hold**: a blocker can cause unauthorized access, data loss, unrecoverable deployment, or failure of a core journey.
- **Conditional**: no confirmed blocker, but important gaps or runtime unknowns remain.
- **Ready for the stated scope**: all scoped blockers are verified closed. This is not a security or compliance certification.

## Minimum review areas

| Area | Useful evidence |
| --- | --- |
| Reproducibility | pinned dependencies, setup instructions, environment template |
| Quality gates | tests, lint, type checks, build, CI results |
| Security | secret handling, auth boundaries, dependency review, security policy |
| Operations | health checks, structured logs, alerts, runbooks |
| Data | migrations, backup/restore evidence, retention behavior |
| Delivery | deployment config, staged rollout, rollback procedure |

Repository files cannot prove deployed secrets, cloud permissions, alert delivery, backups, or rollback success. Keep those items unknown until runtime evidence is supplied.
