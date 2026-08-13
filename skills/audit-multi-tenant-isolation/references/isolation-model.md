# Tenant isolation model

Tenant context should originate from authenticated membership or a trusted machine identity, not a request body or arbitrary query parameter.

Enforce isolation at every boundary: object lookup, list/filter, create/update/delete, uniqueness, joins, exports, search index, cache key, storage prefix, queue/job payload, analytics, and administrative tools. Database row-level security is defense in depth only when session context and privileged bypasses are controlled and tested.

The minimum regression suite uses two tenants with colliding object shapes and verifies negative read, write, list, export, cache, and background-job cases.
