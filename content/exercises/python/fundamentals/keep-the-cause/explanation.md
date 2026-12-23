Raising inside an `except` block always stores the exception being handled on the new one as `__context__`, and the traceback reads "During handling of the above exception, another exception occurred", which suggests a bug in the handler.

`raise New(...) from err` also sets `__cause__ = err` and `__suppress_context__ = True`.
The traceback then reads "The above exception was the direct cause of the following exception", and code can reach the root error through `e.__cause__`.
`raise New(...) from None` is the opposite choice: hide the original on purpose.

Rule of thumb: when translating an exception into your own type, always `from err` or `from None`, never neither.
