`traced` records each call's function name in `CALLS`, and that part works.
But a decorated function no longer looks like itself: `refund.__name__` is `'wrapper'` and its docstring is gone, which breaks logs, `help()` and routing tables keyed by name.

Make the decorated function keep its own name and docstring.
