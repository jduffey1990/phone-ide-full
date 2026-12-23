Idiom: date + timedelta(days=n)

WHAT YOU ARE WRITING
--------------------
    add_days(s, n) -> str

    s is "YYYY-MM-DD", n is an int (may be negative).
    Return the shifted date as "YYYY-MM-DD".

THE MECHANISM
-------------
    string -> object -> add duration -> string
        d = date.fromisoformat(s)
        d = d + timedelta(days=n)
        return d.isoformat()
    `d + 1` is a TypeError. `s + timedelta(...)` is a TypeError. Only
    object + timedelta works.

EXAMPLES
--------
    add_days("2022-02-27", 3)   == "2022-03-02"
    add_days("2022-01-01", -1)  == "2021-12-31"
    add_days("2022-02-04", 0)   == "2022-02-04"
