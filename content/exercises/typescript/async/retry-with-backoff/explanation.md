Each `await fn()` inside the `try` suspends the function until that attempt settles; a rejection resumes it by throwing at the `await`, which lands in the `catch`.
Writing `return fn()` instead would hand the pending promise out of the `try` and the catch would never see a failure, so nothing would ever retry.

The delay is `100 * 2 ** (attempt - 1)`: each wait doubles, which spreads retries out quickly when a dependency is struggling instead of hammering it at a fixed rate.
Checking "was that the last attempt" before sleeping avoids a pointless final wait that only delays the error.

Injecting `sleep` keeps the function honest to test: the tests see exactly which waits were asked for, and no real time passes.

Rule of thumb: production retries add jitter (a random fraction of the delay) so many clients do not retry in lockstep, cap the maximum delay, and retry only errors that can succeed on a second try (timeouts, 429, 503, not 400).
