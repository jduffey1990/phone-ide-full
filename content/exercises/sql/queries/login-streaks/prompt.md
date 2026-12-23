A streak is a run of consecutive days on which a user logged in at least once.
Users can log in more than once a day, and the `events` table also holds other kinds of events.

List every login streak.

`events.at` holds a date and a time, like `2026-06-01 08:15`.
In SQLite, `date(at)` gives `2026-06-01`, and `julianday(day)` gives a day number.

Columns: `user_id`, `streak_start`, `streak_end`, `days`, ordered by `user_id`, then `streak_start`.

| user_id | streak_start | streak_end | days |
| --- | --- | --- | --- |
| 1 | 2026-06-01 | 2026-06-03 | 3 |
| ... | ... | ... | ... |

Tables:

- `events(id, user_id, kind, at)`
