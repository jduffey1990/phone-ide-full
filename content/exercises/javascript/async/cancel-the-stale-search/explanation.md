An `AbortController` owns one `AbortSignal`.
Calling `controller.abort()` flips `signal.aborted` to `true` and fires an `abort` event on the signal; anything listening (a `fetch`, a stream, your own code checking `signal.aborted`) reacts.
`fetch` rejects with an `AbortError` and closes the connection.

The split matters: the work gets only the signal, so it can listen but cannot cancel anything else, and the caller keeps the controller.
A signal aborts once, for good, so every search needs a fresh controller.

Without this, a slow response for `"c"` can arrive after the fast one for `"cat"` and overwrite the newer results.

Rule of thumb: anything a user can start again before it finishes (search, filters, route changes) should cancel its predecessor.
Treat an `AbortError` as "nothing to report", not as a failure to show.
