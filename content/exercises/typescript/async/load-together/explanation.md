Calling `api.user(id)` runs the function synchronously up to its first `await`, which is where the request goes out, and hands back a promise for the result.
The work is already happening; `await` only decides when this function pauses to read the answer.

In the stub, `await api.user(id)` suspends `loadProfile` before `api.posts(id)` is even called, so total time is the sum of both.
`Promise.all([api.user(id), api.posts(id)])` calls both first (two requests out), then waits once; total time is the slower of the two.
It also rejects as soon as either one rejects, with that error.

Starting both into variables and awaiting them one by one also overlaps, but if the second rejects while you are still awaiting the first, nothing is listening to it yet, and the runtime reports an unhandled rejection.
`Promise.all` attaches to both immediately.

Rule of thumb: independent awaits in a row are a smell; start everything that does not depend on something else, then await once.
