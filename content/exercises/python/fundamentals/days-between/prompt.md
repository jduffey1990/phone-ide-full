Idiom: subtracting two date objects gives a timedelta; read its .days

WHAT YOU ARE WRITING
--------------------
    days_between(a, b) -> int

    a and b are "YYYY-MM-DD" strings. Return the number of days from a to b.
    Positive if b is later, negative if earlier, 0 if equal.

THE MECHANISM
-------------
    date.fromisoformat(b) - date.fromisoformat(a)  -> timedelta
    timedelta.days                                 -> int
    Strings can't be subtracted. Objects can.

EXAMPLES
--------
    days_between("2022-02-04", "2022-02-28") == 24
    days_between("2022-02-28", "2022-03-01") == 1     # non-leap year
    days_between("2024-02-28", "2024-03-01") == 2     # leap year, for free
    days_between("2022-03-01", "2022-02-01") == -28
