`withTimeout` should resolve with the task's result, or reject with `timed out after <ms>ms` if the task takes too long.

The stub gets the race right but leaks:

- on timeout, the task keeps running: abort the signal the task was given
- when the task finishes first, the timer is still pending: clear it

`timers` works like `setTimeout` and `clearTimeout`; tests pass a fake clock.
