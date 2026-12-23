Each format gets its own try block, and the first one that parses wins.
`fromisoformat` did not accept a trailing `Z` before Python 3.11, so swapping it for `+00:00` first keeps the code portable.
`strptime` with `%I` and `%p` reads a 12 hour clock and `isoformat()` writes it back as 24 hour.
