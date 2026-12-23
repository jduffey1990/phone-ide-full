A search box should query the server only once the user stops typing for `ms` milliseconds, and it should search for the latest text.

Write `debounce(fn, ms, timers)`, returning a function that takes the same arguments as `fn`.
`timers` has `setTimeout` and `clearTimeout` with the usual signatures; tests pass a fake clock.

Typing `v`, `vu`, `vue` 100ms apart with `ms = 300` calls `fn("vue")` once, 300ms after the last key.
