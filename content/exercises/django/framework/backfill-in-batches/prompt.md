`customer` has 5 million rows, and this command fills the new `email_normalized` column.

As written it loads every row into Python and sends one `UPDATE` of every column per customer.

Rewrite `handle` so that:

- the database does the work, a few thousand rows per statement,
- only `email_normalized` is written,
- a rerun after a crash skips rows already done.
