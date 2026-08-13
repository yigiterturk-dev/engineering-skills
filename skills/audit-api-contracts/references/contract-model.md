# Contract model

Review six surfaces: routing, request schema, authorization, response schema, errors, and compatibility.

- **Breaking:** an existing valid consumer can fail or change meaning.
- **Behavior drift:** implementation and authoritative contract disagree without proven breakage.
- **Documentation gap:** behavior exists but consumer-facing evidence is absent.
- **Unknown:** deployed behavior, consumer usage, or version policy is unavailable.

Check required/optional fields, nullability, enums, defaults, status codes, pagination, ordering, idempotency, rate limits, and deprecation. A TypeScript type does not prove runtime validation.
