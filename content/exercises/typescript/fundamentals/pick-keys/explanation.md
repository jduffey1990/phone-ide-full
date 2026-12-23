`Pick<T, K>` is a type-level promise that the result has keys `K`; it generates no code, so the runtime is yours to write.

Copying with `out[k] = obj[k]` for every listed key creates `email: undefined` when `obj` had no `email`.
That is a different object: `"email" in out` is true, `Object.keys` lists it, and spreading it over another object (`{ ...saved, ...patch }`) overwrites a real email with `undefined`.

`Object.hasOwn(obj, k)` checks the object's own properties only, so inherited names like `toString` never sneak in, and a key that exists with the value `undefined` is still copied, because it does exist.

Rule of thumb: "missing" and "present but undefined" are different states at runtime; copy code should preserve which one it saw.
