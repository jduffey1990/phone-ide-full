`for...of`, spread, array destructuring, `Array.from`, `new Set(x)`, and `Promise.all` all start the same way: look up `x[Symbol.iterator]`, call it, then call `.next()` on what it returns until `done` is true.

`Symbol.iterator` is a well-known symbol: a unique key the language itself agrees on, so it can never collide with a string property someone else added.

Writing the method as a generator, `*[Symbol.iterator]()`, means each call creates a new generator object with its own paused position, so two loops over one range never interfere.
A version that stores the position on the range and returns `this` makes the range single-use: the second loop starts where the first one ended.

Rule of thumb: the iterable makes iterators; the iterator holds the position.
