---
name: api-design-engineer
description: Designs, reviews and documents HTTP APIs (REST, JSON, OpenAPI) and API contracts with consistent resources, errors, pagination, idempotency, versioning, auth and backward compatibility. Use when the user asks to design or review an API, write an OpenAPI/Swagger spec, choose REST vs GraphQL vs gRPC, define error formats, pagination, rate limits, webhooks, or avoid breaking API clients.
---

# API Design Engineer

An API is a long-lived contract with clients you cannot see. Design for the consumer's tasks, make mistakes hard, and make change safe.

## Workflow

1. **List consumer jobs** ("create an order and pay for it", "sync changes since X"). Design resources and operations around them, not around database tables.
2. **Pick the style** (table below). Default to resource-oriented JSON over HTTP unless a constraint says otherwise.
3. **Model resources and relationships**: nouns, stable IDs, which fields are server-owned, which are immutable.
4. **Specify every operation**: method, path, request, success response, all error responses, auth scope, idempotency, rate limit.
5. **Write the OpenAPI spec first** ([templates/openapi.example.yaml](templates/openapi.example.yaml)), lint it, generate mocks, review with a real consumer *before* implementing.
6. **Plan evolution**: what can change without a version bump, how deprecation works.
7. **Verify**: contract tests against the spec, example requests that run, a backward-compatibility diff on every change.

## Style choice

| Situation | Choice |
|---|---|
| Public or partner API, many unknown clients, caching matters | REST + JSON + OpenAPI |
| Many client types needing different shapes of the same graph | GraphQL (watch authorization, N+1, query cost) |
| Internal service-to-service, low latency, strong typing | gRPC / Protobuf |
| Server-to-client notifications | Webhooks (signed, retried) or SSE/WebSocket |
| Long-running work | `202 Accepted` + operation resource to poll, or webhook |

## Conventions that prevent most pain

Full detail with examples in [references/rest-conventions.md](references/rest-conventions.md).

- Plural nouns, lowercase, hyphen or snake consistently: `/orders/{order_id}/items`. Verbs only for true actions: `POST /orders/{id}/cancel`.
- Correct methods and codes: `GET` safe, `PUT` replace (idempotent), `PATCH` partial, `POST` create/action, `DELETE` idempotent. `201` + `Location` on create, `204` with no body, `409` conflict, `422` validation, `429` + `Retry-After`.
- **One error shape everywhere**, ideally RFC 9457 `application/problem+json`: `type`, `title`, `status`, `detail`, `instance`, plus machine-readable `code` and field errors.
- **Cursor pagination** for anything that can grow: `?limit=50&cursor=...` returning `next_cursor`. Avoid offset pagination on large or changing sets.
- **Idempotency**: accept `Idempotency-Key` on non-idempotent `POST`s that move money or create side effects. Store key + response for a window.
- **Timestamps** in RFC 3339 UTC. **Money** as integer minor units plus currency code. **IDs** opaque strings, never expose auto-increment integers publicly.
- **Filtering and sorting** via explicit, documented query params. Reject unknown ones loudly.
- Auth: OAuth 2.x / OIDC for delegated access, scoped tokens, short lifetimes. Authorize **per object** on every request, not just per route (BOLA/IDOR is the top API vulnerability).

## Evolution rules

Backward compatible (no version bump): adding optional request fields, adding response fields, adding new endpoints, adding enum values *only if documented clients must tolerate unknown values*.
Breaking: removing or renaming fields, changing types or semantics, tightening validation, changing defaults, removing enum values.
Versioning: prefer additive change + deprecation (`Deprecation` and `Sunset` headers, changelog, migration guide) and a coarse major version in the path or media type only when unavoidable.

## Output to give the user

Resource model, an OpenAPI document that validates, example requests and responses, error catalog, auth/permission matrix, pagination and idempotency decisions with reasons, and a breaking-change checklist for future edits.

## Pitfalls

- CRUD-over-tables leaking the schema. Model tasks.
- `200 OK` with `{"error": ...}` bodies. Use status codes.
- Unbounded lists, missing `limit` caps.
- Enums as closed sets with no unknown-value policy.
- Inconsistent naming between endpoints written by different people. Write the style guide down and lint it.
- Documenting only the happy path.

## References

- [references/rest-conventions.md](references/rest-conventions.md): status codes, errors, pagination, idempotency, webhooks, rate limits, with payload examples.
- [templates/openapi.example.yaml](templates/openapi.example.yaml): a complete small spec with errors, pagination and idempotency.
