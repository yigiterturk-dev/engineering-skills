# Migration safety

Prefer expand/migrate/contract:

1. add backward-compatible schema;
2. deploy dual-compatible application code;
3. backfill in bounded resumable batches;
4. verify parity and observe;
5. remove old reads/writes;
6. contract only after rollback windows close.

Review locks, table rewrites, index build mode, transaction duration, replication lag, disk headroom, constraint validation, default evaluation, and retry semantics. `DOWN` syntax alone is not a recovery plan when data has been deleted or transformed.
