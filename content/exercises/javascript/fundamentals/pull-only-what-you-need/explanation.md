Calling a generator function runs none of its body.
It returns a generator object paused at the top, and each `next()` resumes it until the following `yield`, hands that value out, and freezes the frame again.
That is why an endless `for (;;)` inside a generator is safe: it advances one step per `next()`.

The flip side is that every `next()` really does run code in the source.
A loop that checks the count at the top of each iteration has already pulled the (n+1)th value before deciding to stop.
For a source that pages through an API, that is one wasted request.
Yield first, then check.

Leaving a `for...of` early (with `return` or `break`) calls the source's `return()`, which runs its `finally` blocks, so files and connections close.

Rule of thumb: check the stopping condition right after the work, not before the next pull.
