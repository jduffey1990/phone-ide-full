`sleep(ms, signal, timers)` resolves after `ms`.

- If `signal` aborts first, reject right away with `signal.reason` and clear the timer.
- If `signal` is already aborted when `sleep` is called, reject right away and start no timer.

`timers` works like `setTimeout` and `clearTimeout`; tests pass a fake clock.
