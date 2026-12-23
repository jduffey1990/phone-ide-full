`withTimeout(promise, ms, delay)` resolves or rejects like `promise`, unless `ms` milliseconds pass first.
Then it rejects with an `Error` whose message is `timed out after <ms>ms`.

`delay(ms)` returns a promise that resolves after `ms` milliseconds.
Tests pass a fake one, so nothing actually waits.
