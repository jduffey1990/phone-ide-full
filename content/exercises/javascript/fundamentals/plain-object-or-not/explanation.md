`typeof` reports the value's type tag, and every kind of object shares one tag.
The first engine stored `null` as a null pointer whose tag bits read as "object"; the bug shipped, and the spec kept it, so `typeof null === "object"`.

Arrays are objects with a special `length`, so `typeof []` is `"object"` too.
`Array.isArray` asks the engine whether the value is an exotic array object, which works across iframes and workers where `instanceof Array` does not.
Functions get their own answer, `"function"`.

Rule of thumb: `value !== null && typeof value === "object" && !Array.isArray(value)`.
If Dates and Maps should not count either, check `Object.getPrototypeOf(value) === Object.prototype` instead.
