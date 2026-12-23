`strftime('%w', ...)` follows the C library convention: 0 is Sunday, 1 is Monday, through 6 for Saturday.
It also returns text, so `'0'` sorts first and the Sunday booking leads the report.

Mapping `'0'` to 7 and casting the rest to integers gives Monday 1 through Sunday 7, which sort as numbers.
`(CAST(strftime('%w', d) AS INTEGER) + 6) % 7 + 1` is the arithmetic version of the same mapping.

Postgres has both conventions built in: `EXTRACT(DOW FROM d)` is 0 for Sunday, and `EXTRACT(ISODOW FROM d)` is 1 for Monday through 7 for Sunday.
SQLite 3.46 and later also accepts `strftime('%u', d)` for the ISO number.

Rule of thumb: whenever weekdays are numbered, check where Sunday goes before you sort or compare.
