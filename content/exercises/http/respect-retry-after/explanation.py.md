A plain `dict` lookup is case-sensitive, so `headers["Retry-After"]` misses `retry-after`.
Real clients wrap headers in a case-insensitive mapping; here a small loop comparing `key.lower()` does the same.
`str.isdigit()` is the "whole number" test: it is false for an HTTP date, for `"1.5"`, and for an empty string.
Check `is not None` before it, since a missing header is `None` and has no `isdigit`.
