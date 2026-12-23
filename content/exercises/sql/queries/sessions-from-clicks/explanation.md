Two passes over each user's events, both window functions.

First, `LAG` compares each event with the same user's previous one and writes a flag: 1 if this event starts a session, else 0.
The first event has no previous one, so the gap is `NULL`, the `<= 1800` test is not true, and the `ELSE` makes it a start.
Writing the test as "stays in the session" puts the `NULL` on the right side for free.

Second, a running `SUM` of the flags turns them into session numbers: it goes up by one at every start and holds steady in between.
That cumulative-sum-of-flags step is the general trick for "new group whenever something happens".

The 09:10 to 09:40 gap is exactly 1800 seconds and stays in session 1, which is why the boundary is `<=` and why the times are compared as whole seconds instead of floating-point days.
In Postgres, `at - LAG(at) OVER w <= interval '30 minutes'` on a `timestamp` column says the same thing.

Rule of thumb: flag the boundaries with `LAG`, number the groups with a running `SUM`, then aggregate.
