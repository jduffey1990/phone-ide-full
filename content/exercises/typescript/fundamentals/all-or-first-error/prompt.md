Combine a list of results into one.

- When every result is ok, return `{ ok: true, value: [...every value, in order] }`.
- Otherwise return the first failed result itself, unchanged.

`[{ ok: true, value: 1 }, { ok: false, error: "bad" }, { ok: false, error: "worse" }]` gives `{ ok: false, error: "bad" }`.
