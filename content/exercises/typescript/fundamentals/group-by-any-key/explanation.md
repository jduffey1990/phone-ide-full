`{}` is not empty.
It is an object whose prototype is `Object.prototype`, and reading `groups["constructor"]` walks up that chain and finds the `Object` function.
`??=` sees a value that is not nullish, skips the assignment, and `.push` is called on a function: TypeError.
`"__proto__"` is worse: it is an accessor on `Object.prototype`, so reading it returns the prototype and assigning to it changes the prototype instead of creating a key.

`Object.create(null)` makes an object with no prototype at all.
Every lookup misses unless you put the key there yourself, and `__proto__` is just a string.
`Object.groupBy`, newer than this code, returns exactly such a null-prototype object for the same reason.

A `Map` avoids the whole problem (keys are never confused with methods) and is the better default when keys come from data.
Use a null-prototype object when the result has to be a plain record, for JSON or for an API that expects one.

Rule of thumb: keys from user data never go into a `{}` literal.
