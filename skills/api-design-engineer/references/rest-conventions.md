# REST conventions with examples

## Contents
- Status codes
- Error format
- Pagination
- Idempotency
- Webhooks
- Rate limiting
- Partial updates
- Long-running operations

## Status codes
| Code | Use |
|---|---|
| 200 | Success with body |
| 201 | Created; include `Location` and the new resource |
| 202 | Accepted for async processing |
| 204 | Success, no body (DELETE, some PUT) |
| 400 | Malformed request (bad JSON, wrong type) |
| 401 | Missing or invalid credentials |
| 403 | Authenticated but not allowed |
| 404 | Not found (also use to avoid leaking existence) |
| 409 | State conflict (duplicate, version mismatch) |
| 412 | `If-Match` precondition failed |
| 422 | Well-formed but semantically invalid |
| 429 | Rate limited; send `Retry-After` |
| 5xx | Server fault; never blame the client |

## Error format (RFC 9457)
```http
HTTP/1.1 422 Unprocessable Content
Content-Type: application/problem+json

{
  "type": "https://api.example.com/problems/validation-error",
  "title": "Validation failed",
  "status": 422,
  "detail": "2 fields are invalid.",
  "instance": "/orders",
  "code": "validation_error",
  "request_id": "req_8f3a",
  "errors": [
    { "field": "items[0].quantity", "code": "min", "message": "Must be at least 1" }
  ]
}
```
Stable machine `code` values are part of the contract. Human text may change.

## Pagination
```http
GET /orders?limit=50&cursor=eyJpZCI6MTIzfQ
```
```json
{ "data": [ ... ], "next_cursor": "eyJpZCI6MTczfQ", "has_more": true }
```
Cursors are opaque, signed or encoded server-side state. Enforce a max `limit`. Sort by a unique, stable key.

## Idempotency
```http
POST /payments
Idempotency-Key: 7f1c1f9e-4f7c-4b0a-9b7d-2a1a0c6f9c11
```
Server stores `(key, request hash) -> response` for 24h. Same key + same body returns the stored response. Same key + different body returns `409` or `422`. Concurrent duplicates wait or return `409`.

## Webhooks
- Sign payloads (HMAC SHA-256 over timestamp + body), include `timestamp` and verify tolerance (5 min) to prevent replay.
- Retry with exponential backoff for 24 to 72 hours; deliver **at least once**, so consumers must dedupe by `event.id`.
- Provide a replay/resend endpoint and a delivery log.

## Rate limiting
Return `429` with `Retry-After`. Expose limits via headers (the IETF `RateLimit` header fields draft or your own consistent set). Limit per credential and per IP, with stricter limits on auth endpoints.

## Partial updates
`PATCH` with JSON Merge Patch (`application/merge-patch+json`) for simple cases, JSON Patch for array operations. Use `ETag` + `If-Match` for optimistic concurrency and respond `412` on conflict.

## Long-running operations
```http
POST /exports            -> 202 Accepted, Location: /operations/op_91
GET  /operations/op_91   -> { "status": "running", "progress": 0.4 }
GET  /operations/op_91   -> { "status": "succeeded", "result_url": "/exports/exp_7" }
```
