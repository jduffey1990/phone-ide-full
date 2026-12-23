`@traced` above `def refund` means `refund = traced(refund)`.
The name `refund` now points at `wrapper`, a different function object whose `__name__`, `__doc__` and `__qualname__` describe `wrapper`.

`functools.wraps(fn)` is itself a decorator applied to `wrapper`.
It copies `__module__`, `__name__`, `__qualname__`, `__doc__` and `__annotations__` from `fn`, merges `__dict__`, and sets `wrapper.__wrapped__ = fn`.
`inspect.signature` follows `__wrapped__`, so tools see the original parameters too.

Rule of thumb: every wrapper inside a decorator gets `@functools.wraps(fn)`.
