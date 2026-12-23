`once(init)` returns a function that runs the async `init` the first time it is called and gives every caller the same result.

- Callers that arrive while `init` is still running wait for that same run; `init` never runs twice at once.
- If `init` fails, every waiting caller gets the error, and the next call tries again.
