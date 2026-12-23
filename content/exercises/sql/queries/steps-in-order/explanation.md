Events are one row per thing that happened, but a funnel is about people.
The `firsts` CTE collapses each user to one row, using conditional `MIN`s to put the first time of each step in its own column.

Now the order of steps is a comparison between columns of the same row.
Mia's purchase came from a direct link with no view, and Sam carted before he ever viewed, so neither counts past the step they skipped.
Counting distinct users per kind would report 3 carts and 3 purchases.

Comparing a `NULL` time is unknown, so a user who never reached a step falls out of every later count without any special case.
The timestamps are ISO text, which compares in time order; in Postgres they would be real `timestamp`s.

Rule of thumb: for sequence questions, pivot each user's milestones onto one row, then compare columns.
