`respondAs(req, res, rows)` answers in the format the client asks for in its `Accept` header, taking the types in the order listed (ignore any `;q=` parameters).

- `application/json`, or `*/*`, or no `Accept` at all: JSON via `res.json(rows)`.
- `text/csv`: set `Content-Type: text/csv` and `res.send(toCsv(rows))`.
- Nothing usable: `406` with `{ error: "Not Acceptable" }`.

Every answer carries `Vary: Accept`.
`toCsv` is provided: it returns the rows as CSV text with a header line.
