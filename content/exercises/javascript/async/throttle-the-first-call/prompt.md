`throttle(fn, ms, now)` returns a function that calls `fn` right away, then ignores calls until `ms` milliseconds have passed since that run.

The very first call always runs.

`now()` returns the current time in milliseconds.
Tests pass a fake clock, and the fake clock starts at `0`.
