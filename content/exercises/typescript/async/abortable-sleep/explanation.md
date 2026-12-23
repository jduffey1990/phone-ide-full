An `AbortSignal` is an `EventTarget` with a one-way flag.
`controller.abort(reason)` sets `signal.aborted` to true, stores `reason` (an `AbortError` DOMException if you pass none), and dispatches a single `abort` event to the listeners registered at that moment.
It never fires again, so a listener added after the abort waits forever.
That is why the `signal.aborted` check comes first.

When the abort wins, the scheduled timer is still in the timer queue; clearing it stops a pointless wakeup and lets the closure be collected.
When the timer wins, removing the listener matters for long-lived signals: one signal shared across many sleeps would otherwise collect a listener per call.
`{ once: true }` removes it automatically only if it fires.

Rejecting with `signal.reason` lets the caller decide what cancellation looks like and tell it apart from real failures.

Rule of thumb: any API that takes a signal checks `aborted` up front, listens for `abort`, and cleans up whichever side did not win.
