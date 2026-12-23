Group users into cohorts by signup month.
For each cohort, count its users and how many of them had any event in the calendar month right after their signup month.

`events.at` holds a date and a time, like `2026-06-01 09:00`.
In SQLite, `strftime('%Y-%m', d, 'start of month', '+1 month')` gives the month after the date `d`.

Columns: `cohort` (like `2026-05`), `users`, `retained`, ordered by `cohort`.

Tables:

- `users(id, name, signed_up_on, plan)`
- `events(id, user_id, kind, at)`
