Vue does not await an async watcher callback.
Each change of `userId` starts another independent run, and nothing stops an older run from resuming after a newer one and writing `user`, `error`, or `loading`.

The third argument, `onCleanup`, registers a function that Vue calls just before the next run of this watcher, and also when the component unmounts.
That is the moment the old run becomes stale, so it aborts its own controller.
An aborted `fetch` rejects with an `AbortError`, and even a fetch that already finished leaves `controller.signal.aborted` true, so the checks after the `await` keep the old run from touching state that now belongs to the new one.

The `finally` guard is the easy one to miss: without it, the stale run flips `loading` off while the new request is still in flight.

Vue 3.5 adds `onWatcherCleanup(fn)`, imported from `vue`, which does the same but must be called before the first `await`.

Rule of thumb: every async watcher answers two questions, what to cancel when the source changes, and which writes to skip if it was cancelled.
