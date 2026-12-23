`lstrip("TICKET-")` does not see a word.
It builds the set `{T, I, C, K, E, -}` and drops characters from the left for as long as each one is in that set, so `'TICKET-TEST-7'` loses `TICKET-TE` and comes back as `'ST-7'`.
`removeprefix` (Python 3.9+) checks `startswith` once and slices off exactly that many characters, or returns the string unchanged.

Rule of thumb: `strip` family for character classes like whitespace or zeros, `removeprefix` and `removesuffix` for literal text.
