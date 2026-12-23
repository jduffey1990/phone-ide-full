Payments are recorded in two tables, one for card and one for cash.

Return the total amount taken across both.
Two payments of the same amount are still two payments.

Columns: `total_cents`.

Tables:

- `card_payments(id, paid_on, amount_cents)`
- `cash_payments(id, paid_on, amount_cents)`
