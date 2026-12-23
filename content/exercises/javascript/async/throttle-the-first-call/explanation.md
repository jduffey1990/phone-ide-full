The throttle keeps one number: when `fn` last ran.
A call is allowed when `now() - lastRun` is at least `ms`.

Starting `lastRun` at `0` reads as "it ran at the epoch".
With the real clock that is 1970, so it works by accident; with a clock that starts at 0 (a fake in tests, `performance.now()` early in a page's life, a game loop), the first call looks too recent and is dropped.
`-Infinity` says what you mean: any real time minus `-Infinity` is `Infinity`, which is never less than `ms`.

This is a leading-edge throttle: dropped calls are gone.
Lodash's version also has a trailing edge that runs once more with the last dropped arguments.

Rule of thumb: when a variable means "never happened yet", give it a value no real event can produce, not one that happens to be convenient.
