`transaction.atomic()` runs `BEGIN` on the way in, or `SAVEPOINT` when it is nested inside another atomic block.
On the way out, `__exit__` looks at the exception: none means `COMMIT` (or `RELEASE SAVEPOINT`), one means `ROLLBACK` (or `ROLLBACK TO SAVEPOINT`).
Then it returns `False`, so the exception keeps propagating to the caller.

A context manager that swallows the exception turns a failed transfer into a silent no-op that the caller reports as success.
And restoring with `update` alone would keep keys that were added inside the block, which is a partial write.

The nesting case is why savepoints exist: the inner block can fail and roll back alone while the outer one carries on.
That is also the only safe way to catch a database error inside `atomic()`: wrap the risky part in its own inner `atomic()`.
Catching `IntegrityError` without one leaves the outer transaction broken, and the next query raises `TransactionManagementError`.

Rule of thumb: put `try` around `atomic()`, not inside it.
