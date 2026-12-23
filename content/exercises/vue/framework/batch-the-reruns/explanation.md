`queueJob` adds the job to a `Set`, so a second `add` of the same function does nothing.
The first job queued in a tick also schedules `flush` with `Promise.resolve().then(...)`, a microtask.
Microtasks run after the current synchronous code and before the browser paints or handles the next event, so every change made in this tick lands before the flush.

`flush` deletes each job before calling it, then clears `pending`.
Deleting first is what lets the same job be queued again later, and a `Set` iterator visits entries added during the loop, so a job queued by a running job still runs in this flush.

In Vue, each component's render effect has a scheduler that calls `queueJob(update)`, which is why `count.value++` three times renders once.
Vue's real queue also sorts by component id so parents render before children.

Rule of thumb: after changing state, the DOM is not updated yet.
`await nextTick()` before measuring or focusing an element that the change creates.
