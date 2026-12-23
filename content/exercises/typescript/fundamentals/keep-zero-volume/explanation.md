`a || b` converts `a` to a boolean and returns `b` whenever that boolean is false.
`0`, `""`, `NaN`, `null`, `undefined`, and `false` all convert to false, so `0 || 50` is `50` and the muted user comes back at half volume.

`a ?? b` skips the boolean conversion and asks one narrower question: is `a` exactly `null` or `undefined`?
Only then does it return `b`, so `0 ?? 50` is `0`.

Rule of thumb: use `??` for defaults, and keep `||` for when you really mean "any falsy value counts as missing".
