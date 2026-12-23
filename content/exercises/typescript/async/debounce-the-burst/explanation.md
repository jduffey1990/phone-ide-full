The closure holds one timer id.
Every call clears the pending timer, if any, and schedules a new one `wait` ms out, capturing that call's arguments.
As long as calls keep arriving less than `wait` apart, each one cancels the previous timer before it fires, so `fn` only runs when the input has been quiet for `wait` ms, and only the last call's arguments survive.

A tempting wrong version schedules a timer only when none is pending.
That fires `wait` ms after the first call, with the first call's arguments: a different tool (a trailing throttle) with stale data, the classic "search shows results for `h`" bug.

Injecting `timers` is what makes this testable without real waiting: the fake clock moves only when the test says so, so the test is exact and instant.

Rule of thumb: debounce when you care about the final value after input settles (search boxes, autosave, resize); throttle when you want regular updates during continuous input (scroll, drag).
