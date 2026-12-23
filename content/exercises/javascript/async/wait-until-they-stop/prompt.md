`debounce(fn, ms, timers)` returns a function that delays calling `fn` until `ms` milliseconds have passed without another call.
Then it calls `fn` once, with the arguments of the latest call.

`timers` has `setTimeout` and `clearTimeout`, which work like the global ones.
Tests pass fake timers they can move forward by hand.
