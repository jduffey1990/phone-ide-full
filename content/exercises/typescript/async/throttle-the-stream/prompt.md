Return a throttled version of `fn`.

The first call runs right away. After a run, calls are dropped until `interval` ms have passed since that run; the next call after that runs.

With `interval = 100` and calls every 30 ms starting at time 0, runs happen at `0`, `120` and `240`.

`now()` returns the current time in ms; tests pass a fake clock that starts at 0.
