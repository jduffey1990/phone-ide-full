`BETWEEN '2026-02-01' AND '2026-02-28'` means `>= '2026-02-01' AND <= '2026-02-28'`.
`'2026-02-28 16:45'` sorts after `'2026-02-28'`, because it is the same text with more after it, so the afternoon order falls outside.
With real timestamps, as in Postgres, ending at `'2026-03-01'` instead would let in the order placed at exactly midnight on March 1.

`>= start AND < next_start` has neither problem: everything from the first instant of February up to, but not including, the first instant of March.
It also does not need to know that this February has 28 days.

Postgres compares real `timestamp` values instead of text, and `BETWEEN` with a `date` end gets cast to midnight at the start of that day, so the same afternoon order is lost there too.

Rule of thumb: filter time periods as `>= start AND < next_start`, never `BETWEEN` with an end date.
