Return a debounced version of `fn`.

During a burst of calls, `fn` does not run at all. It runs once, `wait` ms after the last call, with the last call's arguments.
A later, separate burst runs it again.

`timers` works like `setTimeout` and `clearTimeout`; tests pass a fake clock.
