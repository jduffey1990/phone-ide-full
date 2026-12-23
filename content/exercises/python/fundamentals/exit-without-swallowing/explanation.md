`with` calls `__enter__`, runs the block, and always calls `__exit__`.
If the block raised, `__exit__` gets the exception's type, value and traceback, and Python then checks its return value: truthy means "handled, carry on after the with", falsy means re-raise.
Returning `None`, which is what a method with no `return` does, counts as falsy.

Swallowing is occasionally the point, as in `contextlib.suppress`, but a cleanup manager should never decide that for its caller.

Rule of thumb: `__exit__` returns nothing unless suppressing the exception is the manager's job.
