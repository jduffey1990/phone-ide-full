`Object.entries` gives the own enumerable properties as pairs, including the ones whose value is `undefined`: a property set to `undefined` still exists.
That is why spreading the object, or setting fields to `undefined`, does not remove them, and why `JSON.stringify` and `Object.keys` disagree about such objects.

The filter decides which pairs reach `Object.fromEntries`.
`value != null` is the one place loose equality earns its keep: `x == null` is true exactly for `null` and `undefined` and nothing else.
A truthy filter would also drop `0`, `""` and `false`, which is how a PATCH that sets a count to zero silently does nothing.

Rule of thumb: `!= null` for "is it there", truthiness only when every falsy value really means absent.
