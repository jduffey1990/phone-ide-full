The lambda body does not contain the value of `channel`.
It contains a reference to a cell, the variable slot in the comprehension's scope, and reads the cell each time the lambda is called.
The loop keeps rebinding that one variable, so by the time anyone calls a sender, the cell holds `'sms'`.

`lambda channel=channel: ...` evaluates the default when each lambda is created and stores it on that lambda, so each one carries its own value.
`functools.partial(fmt, channel)` or a small factory function `def make(c): return lambda: ...` do the same thing more explicitly.

Rule of thumb: closures capture variables, not values.
