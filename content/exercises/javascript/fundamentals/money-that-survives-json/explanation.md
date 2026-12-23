Before serializing any value, `JSON.stringify` checks whether it has a callable `toJSON`.
If so, it calls it (with the key as the argument) and serializes the return value instead.
Date works this way: `Date.prototype.toJSON` returns `toISOString()`, which is why Dates come out as strings.

A BigInt has no JSON form.
JSON numbers are doubles in practice, and silently rounding an exact integer would be worse than failing, so `stringify` throws a TypeError when it reaches one.
With `toJSON` on Money, the BigInt inside is never reached.

Reading it back is the other half: `JSON.parse` gives you the string, and a reviver or an explicit mapping turns it back into Money.

Rule of thumb: let a value type own its wire format with `toJSON`.
Do not patch `BigInt.prototype.toJSON` globally; it changes every BigInt in the program.
