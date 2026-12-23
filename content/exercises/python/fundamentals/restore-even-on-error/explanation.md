`@contextmanager` runs the generator up to `yield` in `__enter__`.
In `__exit__`, a clean block resumes it with `next()`, which runs the code after the `yield`.
A raising block resumes it with `gen.throw(exc)`, which raises the exception at the `yield` itself, so the lines after it are skipped just as they would be in any function.

`try: yield finally: restore` makes the restore run on both paths, and since nothing catches the exception it continues out of the generator and the `with` statement.

Rule of thumb: every `@contextmanager` with cleanup has its `yield` inside `try` and the cleanup in `finally`.
