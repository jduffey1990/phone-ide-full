Idiom: strptime a full timestamp, strftime just the part you want as a key

WHAT YOU ARE WRITING
--------------------
    count_by_month(timestamps, year) -> dict[str, int]

    timestamps are strings like "2017-03-15T14:22:09Z".
    Return {"YYYY-MM": count} for ONLY the given year, keys ascending.
    (Plain dicts keep insertion order, so build it from sorted keys.)

THE MECHANISM
-------------
    dt = datetime.strptime(ts, "%Y-%m-%dT%H:%M:%SZ")   # literal T and Z in the format
    if dt.year == year:
        key = dt.strftime("%Y-%m")
        counts[key] += 1
    Attributes: dt.year, dt.month, dt.day, dt.hour are plain ints.

EXAMPLE
-------
    count_by_month([
        "2016-12-31T23:59:59Z",
        "2017-01-06T09:00:00Z",
        "2017-01-20T18:30:00Z",
        "2017-03-02T00:00:00Z",
        "2018-01-01T00:00:00Z",
    ], 2017) == {"2017-01": 2, "2017-03": 1}
