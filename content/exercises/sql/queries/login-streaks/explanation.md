Number each user's login days in order with `ROW_NUMBER`.
Inside a streak, the date goes up by one each row and so does the row number, so `day - row_number` stays the same.
At a gap the date jumps by more than one while the row number still goes up by one, so the difference changes.
That difference is a label for the streak, called an island, and a `GROUP BY` on it turns each streak into one row.

The `DISTINCT` matters: Ada logs in twice on June 2.
Without it, that day gets two row numbers, the difference shifts, and one streak splits in two.

`julianday` turns the date into a number so it can be subtracted.
In Postgres, `day - ROW_NUMBER() OVER (...)::int` on a `date` gives a date, which works just as well as a label.

Rule of thumb: for gaps and islands, make the sequence unique first, then subtract a row number from it.
