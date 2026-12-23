Write `transaction(db)` for `async with transaction(db):`.

On the way in, `await db.begin()`.
If the block finishes, `await db.commit()`.
If the block fails in any way, including the task being cancelled, `await db.rollback()` and let the failure continue to the caller.
