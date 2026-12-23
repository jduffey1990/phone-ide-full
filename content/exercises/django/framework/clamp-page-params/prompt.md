A list endpoint reads `?page=` and `?size=` and needs `(offset, limit)` for its query.
`query` is the request's query dict: every value is a string.

- `{"page": "3", "size": "10"}` gives `(20, 10)`.
- `{}` gives `(0, 20)`.
- A missing or non-numeric value uses the default: page 1, size `default_size`.
- A page below 1 counts as page 1.
- Size stays between 1 and `max_size`.

No input may raise.
