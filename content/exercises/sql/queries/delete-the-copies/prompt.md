`subscribers` has repeated emails.
Delete every repeat, keeping the oldest row (lowest `id`) for each email.

Rows with no email are not copies of each other and must all stay.

Write the `DELETE` above the `SELECT`; the check looks at what the `SELECT` returns afterwards.

Tables:

- `subscribers(id, email)`
