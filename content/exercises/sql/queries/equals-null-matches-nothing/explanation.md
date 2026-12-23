SQL uses three-valued logic: a comparison is true, false, or unknown.
`NULL` means "no value known", so `coupon = NULL` asks whether an unknown thing equals an unknown thing, and the answer is unknown for every row, even rows where `coupon` is `NULL`.
`WHERE` keeps only rows where the condition is true, so unknown rows are dropped and the result is empty.

`IS NULL` is not a comparison: it is a test of whether a value is present, and it only ever returns true or false.

Rule of thumb: never write `= NULL` or `<> NULL`.
Postgres and SQLite agree here, and neither warns you.
