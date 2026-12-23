A user's session ends when they go more than 30 minutes without an event.
A gap of exactly 30 minutes stays in the same session.

Number each user's sessions from 1 and summarize them.

`events.at` holds a date and a time, like `2026-06-01 09:00`.
In SQLite, `unixepoch(at)` gives the time in whole seconds.

Columns: `user_id`, `session`, `started_at`, `events`, ordered by `user_id`, then `session`.

| user_id | session | started_at | events |
| --- | --- | --- | --- |
| 1 | 1 | 2026-06-01 09:00 | 3 |
| ... | ... | ... | ... |

Tables:

- `events(id, user_id, kind, at)`
