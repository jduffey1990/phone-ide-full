The returned function closes over one variable, `timer`, shared by every call.

Each call clears whatever timer is pending and starts a new one holding this call's arguments.
So during a burst the pending callback keeps being replaced, and only the timer from the last call survives long enough to fire.
`clearTimeout(null)` on the first call is a no-op, so no special case is needed.

Two near misses: skipping calls while a timer is pending (that is a throttle, and it searches for the first text, not the last), and starting a timer without clearing the old one (every keystroke still fires, just late).

In a component, also clear the pending timer in `onUnmounted`, or a search can land on a component that is gone.

Rule of thumb: debounce input that triggers work, throttle input that drives continuous feedback like scroll position.
