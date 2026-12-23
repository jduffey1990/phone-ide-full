A private name like `#balance` is not a string key.
The engine stores it on the instance in a separate slot, keyed by a unique private name that exists only inside the class body's scope.
Outside the class, even writing `account.#balance` is a syntax error, caught before anything runs.

Because it is not a property, `Object.keys`, `for...in`, `JSON.stringify`, spread, and Proxies never see it.
The underscore convention hides nothing: `_balance` is a public property with a polite name.

A getter with no setter makes `balance` read-only.
In strict code, assigning to it throws a TypeError; in sloppy code the write is silently ignored.

Rule of thumb: `#` for real invariants.
TypeScript's `private` keyword is erased at compile time and gives none of this at runtime.
