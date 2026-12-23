The closure keeps one number: when `fn` last ran.
Each call compares the current time with it and either runs (and moves the mark) or returns without doing anything.

Two details decide whether it behaves.
The mark must start at `-Infinity`, not `0`: clocks in tests and `performance.now()` in a fresh page both start near 0, and `0 - 0 < 100` would drop the very first call.
And the mark moves only when `fn` actually runs; moving it on every call means a steady stream of calls never gets through again.

This is the leading-edge throttle, the simplest kind.
Libraries add a trailing call so the final value is never lost, which brings back a timer and its cleanup.

Rule of thumb: throttle on time since the last run, starting from "never ran", and decide up front whether you need the trailing call.
