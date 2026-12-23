`forEach` calls the callback for each element and discards the return value.
An async callback returns a promise, so `forEach` starts all three saves (each runs until its first `await`) and returns `undefined` before any of them finishes.
`saveAll` then resolves right away, with nothing saved yet.

If one of those discarded promises rejects, nobody holds it.
The runtime reports an unhandled rejection (Node may crash the process), and the caller of `saveAll` never sees the error.

A `for...of` loop runs in the async function's own body, so `await` really pauses the loop: one save at a time, in order, and a rejection throws out of the loop and rejects `saveAll`.
If you wanted them in parallel instead, `await Promise.all(items.map(save))` is the version that still waits and still reports.

Rule of thumb: never pass an async function to `forEach`, `filter`, `some`, or `reduce` without handling the promises they return.
