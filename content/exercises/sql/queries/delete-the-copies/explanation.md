For each row, the subquery looks for an older row (smaller `id`) with the same email.
If one exists, this row is a later copy and goes; the oldest row for each email never has an older twin, so it stays.

`older.email = subscribers.email` is unknown when either side is `NULL`, so rows without an email never find a twin and are all kept.

The common version, `DELETE ... WHERE id NOT IN (SELECT MIN(id) FROM subscribers GROUP BY email)`, has a hidden rule: `GROUP BY` puts all `NULL`s in one group, so it keeps only one of the email-less rows.

In standard SQL the subquery sees the table as it was before the delete started, so deleting row 4 does not change the answer for row 7.
In Postgres, `DELETE FROM subscribers s USING subscribers older WHERE older.email = s.email AND older.id < s.id` is the join form of the same idea.

Rule of thumb: before a dedupe `DELETE`, run it as a `SELECT` and decide out loud what happens to `NULL`s.
