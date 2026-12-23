`==` runs the Abstract Equality algorithm, and one of its first rules says: if one side is `null` and the other is `undefined`, the answer is `true`.
`null` and `undefined` are never converted to anything else in that algorithm, so `null == 0` and `undefined == ""` are both `false`, even though `0 == ""` is `true` (both sides convert to the number 0).

That makes `value == null` a precise test for "null or undefined".
`!value` converts to a boolean instead, and also catches `0`, `""`, `false`, and `NaN`.

Rule of thumb: `===` everywhere except `== null`.
ESLint's `eqeqeq` rule has a `"null": "ignore"` option for exactly this.
