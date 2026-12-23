Await `call()` and return its result.
`Transient` is a failure worth retrying: a dropped connection, a busy server.
If `call()` raises `Transient`, wait and try again: first `base` seconds, then double each time, but never longer than `cap`.
After `attempts` tries in total, raise the last `Transient` as is.
Any other error raises at once, with no retry.

Wait with `await sleep(seconds)`, the function passed in, so tests can record the waits.

With `base=0.1, cap=1.0`, a call that fails three times then succeeds waits `0.1, 0.2, 0.4`.
