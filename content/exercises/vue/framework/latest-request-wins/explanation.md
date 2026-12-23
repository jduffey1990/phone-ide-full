Every call to `run` bumps a counter shared through the closure and remembers its own number in `id`.
The `await` suspends that call; by the time it resumes, other calls may have bumped the counter.
If `id` no longer equals `latest`, a newer query exists and this answer is stale, so it is dropped.

Note what is compared: the request order, not the arrival order.
A check like "skip if something newer was already shown" fails the third case, where the stale answer arrives first.

Dropping the answer still lets the stale request run to the end.
To also cancel it, give each call an `AbortController` and abort the previous one; in a Vue `watch`, the cleanup callback is the natural place for that.

Rule of thumb: any time a response is written into shared state after an `await`, ask what happens if two of them are in flight.
