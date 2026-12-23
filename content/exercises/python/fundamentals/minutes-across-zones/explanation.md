`fromisoformat` on the full string returns an aware datetime: the wall-clock fields plus a `tzinfo` holding the fixed offset.
Subtracting two aware datetimes converts both to UTC first, so the result is the real elapsed time.
Slicing the offset off gives naive datetimes, which subtract as bare wall clocks, and 22:30 in Denver minus 06:15 in New York is not a real interval.

Mixing naive and aware raises `TypeError`, which is a feature.
A fixed offset is not a time zone: crossing a DST change needs `zoneinfo.ZoneInfo("America/Denver")`, which knows the rules.

Rule of thumb: keep datetimes aware end to end and store them in UTC.
