`for...of`, spread, `Array.from` and destructuring all follow one protocol.
They call `obj[Symbol.iterator]()` to get a fresh iterator, then call `next()` until it returns `{ done: true }`.

A generator method fits that exactly.
Each call to `*[Symbol.iterator]()` creates a new generator object with its own paused position, so the inner loop in a nested `for...of` gets its own cursor and both run to completion.
`yield*` delegates to the array's own iterator, handing out the elements one at a time without exposing the array.

The common mistake is storing one iterator on the instance and returning it each time.
Iterators are single-use cursors: the second loop gets an exhausted one, or worse, shares a half-used one with the outer loop.

Rule of thumb: `[Symbol.iterator]` should always return a new iterator; a generator method does that for free.
