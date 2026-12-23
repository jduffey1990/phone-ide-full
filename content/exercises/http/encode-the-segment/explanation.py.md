`urllib.parse.quote` percent-encodes every byte that is not in its safe set.
Its default is `safe="/"`, because it was designed for whole paths, so `quote("a/b")` leaves the slash alone.
`quote(value, safe="")` encodes the slash too, which is what one segment needs.

`quote_plus` is the query-string variant: it writes a space as `+`.
