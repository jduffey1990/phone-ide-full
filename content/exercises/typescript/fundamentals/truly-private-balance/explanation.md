`private balance` is a compile-time rule only.
After stripping it is an ordinary public property named `balance`: any JavaScript, any `as any`, any logger or serializer can read and write it.

`#balance` is a different kind of slot.
The engine stores it on the instance outside the normal property table, keyed by the class itself, so it is not a string-named property at all.
`Object.keys`, `for...in`, spread, `JSON.stringify` and `Reflect.ownKeys` never see it, and `a.balance = ...` just creates an unrelated public property.
Code outside the class body that writes `a.#balance` is a syntax error, not a runtime check.

Rule of thumb: `private` documents intent to the compiler; `#` enforces it at runtime.
Use `#` for anything whose integrity matters (balances, tokens, caches), and remember that `#` fields are not visible to subclasses either.
