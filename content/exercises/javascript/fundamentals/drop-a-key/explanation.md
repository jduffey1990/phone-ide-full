`const { password, ...rest } = user` reads `password` into its own binding, then allocates a new object and copies every remaining own enumerable property into it.
`user` is never written to.

`delete` removes the property from the object itself, so every other holder of that object (the caller, a cache, a Vue store) loses the password too.
Setting `password: undefined` on a copy keeps the key: `"password" in result` is still true and `Object.keys` still lists it.
`JSON.stringify` drops undefined values, which is why that version looks fine until something else reads the keys.

Rule of thumb: destructure with rest to drop keys.
If lint flags the unused `password`, turn on `ignoreRestSiblings` in `no-unused-vars`.
