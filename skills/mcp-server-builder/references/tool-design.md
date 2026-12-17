# Tool design patterns

## Contents
- Bad vs good
- Description template
- Pagination and truncation
- Errors the model can recover from
- Annotations

## Bad vs good

```text
# Bad: vague, many knobs, raw output
name: query
description: Query the database
params: sql (string)

# Good: purpose-built, constrained, summarized
name: search_orders
description: Find orders for one customer. Use when the user asks about order status or history.
  Not for refunds; use create_refund. Returns up to `limit` orders, newest first, with id, status,
  total and created_at.
params:
  customer_id: string (e.g. "cus_8213"); get it from find_customer
  status: enum [pending, shipped, delivered, cancelled] (optional)
  limit: integer 1..50, default 10
```

Free-form SQL or "run any request" tools are an injection and cost risk. Offer them only read-only, with row limits and a dedicated low-privilege credential.

## Description template

```text
<What it does in one sentence.>
Use when: <situations>. Do not use for: <adjacent tasks> (use <other_tool>).
Returns: <shape, units, ordering, limits>.
```

## Pagination and truncation

Return `{ items, next_cursor }` and say in the text when results were cut: `Showing 10 of 143. Pass cursor "abc" for more.` Without the hint the model assumes it saw everything.

## Errors the model can recover from

Return the tool error flag (`isError: true` in TS results; raise a tool error in Python SDK) with: what failed, why, and the next valid action.

```text
Invoice 4012 not found for customer cus_8213.
Valid statuses: draft, open, paid. Call search_invoices with customer_id to list invoices.
```

Do not leak stack traces, tokens or internal hostnames.

## Annotations

Set honest hints so clients can gate confirmations:
- `readOnlyHint: true` for pure reads.
- `destructiveHint: true` for deletes and irreversible writes.
- `idempotentHint: true` when repeats are safe.
- `openWorldHint: true` when the tool reaches the public internet.
Hints are advisory. The server must still enforce authorization.
