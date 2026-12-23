The returned function closes over one variable, the id of the pending timer.
Every call clears that timer (clearing an id that already fired, or `undefined`, is a harmless no-op) and schedules a new one.
Only a timer that survives `ms` milliseconds without being replaced ever fires.

Each scheduled arrow closes over the `args` of the call that created it, so the one that fires carries the latest arguments.

Injecting `timers` is what makes this testable without waiting: the fake keeps its own clock, and `advance` runs whatever has come due.
The default, `globalThis`, uses the real ones.

Rule of thumb: debounce what should happen once the user stops (search as you type, autosave, resize).
Throttle (next) what should happen regularly while they keep going.
