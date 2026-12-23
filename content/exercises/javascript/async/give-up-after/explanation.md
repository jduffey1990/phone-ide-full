`Promise.race` subscribes to each input and settles the combined promise with the first one to settle, fulfilled or rejected.
Later settlements are ignored.

The timer side is a promise that rejects when the delay resolves.
Because `race` subscribed to it, that rejection is handled, so it never shows up as an unhandled rejection, even when the work won and the timer fires later.

What `race` does not do is stop the loser.
If the work is a fetch, it keeps downloading after you gave up on it.
To really stop it, pass an `AbortSignal` into the work (the next exercise), and clear the timer when the work wins if timers are scarce.

Rule of thumb: every network call gets a timeout.
For `fetch`, `AbortSignal.timeout(ms)` does the race and the cancel in one.
