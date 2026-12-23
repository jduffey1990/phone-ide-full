The reactive system from the earlier exercises is filled in, now with two options on `effect`: `lazy` (do not run now) and `scheduler` (called instead of rerunning when a dependency changes).
`effect` returns its runner: calling the runner runs `fn`, tracks what it reads, and returns its result.

Write `computed(getter)`, returning a read-only `{ value }` derived from `getter`:

- `getter` does not run until `.value` is read.
- Reading twice without any change calls `getter` once.
- A change to something `getter` read does not call `getter`; the next read does.
- An effect that reads `.value` reruns when the computed's result may have changed.
