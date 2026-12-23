`first_n` takes the first `n` items from an async generator.

The generator holds a resource, like a database cursor, that it releases in a `finally`.
After `first_n` returns, the cursor is often still open.
Make sure the generator's cleanup has run by the time `first_n` returns.
