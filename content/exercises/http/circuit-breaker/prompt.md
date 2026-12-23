Write the breaker's `call`, which runs the async function it is given and returns its result, under these rules:

- Count failures in a row. A success resets the count.
- After `threshold` failures in a row the breaker opens: calls fail at once with the circuit-open error from the starting code, without running the function.
- Once `cooldown` seconds have passed since it opened, the next call is a trial. If the trial works, the breaker closes. If it fails, the breaker opens again for another full `cooldown`.
- Errors from the function always reach the caller unchanged.

The clock function handed to the breaker gives the current time in seconds.
