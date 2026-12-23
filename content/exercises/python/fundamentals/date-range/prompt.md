Idiom: the while-loop walk with timedelta(days=1)  (this is the core of the
       real Atlas problem)

WHAT YOU ARE WRITING
--------------------
    date_range(start, end) -> list[str]

    Both args are "YYYY-MM-DD". Return every date from start through end
    inclusive, as "YYYY-MM-DD" strings, ascending. If end < start return [].

THE MECHANISM
-------------
    cur, stop = date.fromisoformat(start), date.fromisoformat(end)
    out = []
    while cur <= stop:          # objects compare chronologically
        out.append(cur.isoformat())
        cur += timedelta(days=1)
    Alternative: n = (stop - cur).days; [ (cur + timedelta(days=i)).isoformat() for i in range(n + 1) ]

EXAMPLES
--------
    date_range("2022-02-27", "2022-03-02") == ["2022-02-27","2022-02-28","2022-03-01","2022-03-02"]
    date_range("2022-02-04", "2022-02-04") == ["2022-02-04"]
    date_range("2022-02-05", "2022-02-04") == []
