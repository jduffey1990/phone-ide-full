Get the parsed JSON at `url`, but give up once a time limit has passed.

- Giving up must actually cancel the request, not just stop waiting for it.
- When it gives up, it fails with an error whose message contains `timed out`.
- Any other failure comes through unchanged, even one that looks like a timeout or a cancellation but was not caused by your time limit.
- When the response arrives in time, nothing is left scheduled to fire later.
