`sort()` with no argument compares numbers as strings, so `-1` sorts after `-4` and `10` before `9`: pass `(a, b) => a - b`.
A `Set` compares arrays by identity, so it does not de-duplicate triplets unless you store them as strings.
