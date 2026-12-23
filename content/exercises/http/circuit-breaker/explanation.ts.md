`class CircuitOpen extends Error {}` is enough for callers to tell "failing fast" from a real failure with `instanceof`.
`catch (err) { ...; throw err; }` records the failure and rethrows the same error object, which is what keeps errors unchanged for the caller.
Compare the open time with `!== null`, not truthiness: a breaker that opened at time `0` is still open.
