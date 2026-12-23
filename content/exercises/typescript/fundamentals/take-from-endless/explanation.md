Calling a generator function runs none of its body.
It returns an iterator, and each `next()` resumes the body until the next `yield`, then freezes it again with all its locals intact.
An endless `for (;;) { yield i }` is fine because nothing runs unless someone asks.

So the count of `next()` calls is the count of items produced.
Checking `out.length === n` before pushing means you only find out you are done after pulling one more item than you needed, and `n = 0` would pull one for nothing.

`break` out of a `for...of` does one more thing: it calls the iterator's `return()` method.
For a generator that resumes it as if `return` were at the paused `yield`, so its `finally` blocks run and file handles, locks, or subscriptions get released.
A hand-written `while` loop over `next()` skips that unless you call `return()` yourself.

Rule of thumb: decide whether to stop before asking for the next item, and let `for...of` manage the iterator's lifetime.
