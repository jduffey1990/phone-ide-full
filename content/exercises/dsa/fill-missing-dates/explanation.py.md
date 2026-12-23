`date.fromisoformat("2022-02-04")` parses the string and `.isoformat()` writes it back, so no format string is needed.
`current += timedelta(days=1)` is the one-day step.

`list(data)` copies the list but not the records inside it, which is enough here because no record is modified.
