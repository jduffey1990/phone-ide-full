Each call to `once` creates a new environment holding `called` and `result`, and the returned arrow keeps that environment alive.
That is why two wrappers do not interfere: they close over different environments.

The stub uses the result as its own "has it run" marker.
That works until `fn` legitimately returns `undefined`, which is the common case for exactly what `once` is used for: an `init()` or `connect()` that returns nothing.
Every call then looks like the first one and the side effect repeats.

A separate boolean asks the real question.
Setting it before calling `fn` also means a re-entrant call (fn calling the wrapper) does not run `fn` twice.

Rule of thumb: never use a value as a sentinel when that value is in the function's range; keep the state you mean in its own variable.
