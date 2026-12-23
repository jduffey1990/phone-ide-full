`GROUP BY` builds one bucket per distinct value of the grouping columns.
Group by `name` and both Sams land in the same bucket: one row, with their shipping added together.
SQLite even lets you select `c.id` from that merged bucket and quietly picks one of the two ids, which makes the bug look like real data.
Postgres refuses with "must appear in the GROUP BY clause", which is the better behavior.

Group by `c.id` and each person is a bucket.
`c.name` is listed too because it is what you want to show.
Postgres would accept `GROUP BY c.id` alone, because it knows `name` depends on the primary key.

Rule of thumb: group by the identity of the thing you are counting, then add the display columns.
