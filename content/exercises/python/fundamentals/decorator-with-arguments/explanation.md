`@retry(3)` is an expression evaluated first: `retry(3)` runs and must return a decorator.
Python then applies that result: `ping = decorate(ping)`.
So the layers are `retry(times)` returning `decorate(fn)` returning `wrapper(*args, **kwargs)`, each closing over the variables of the one outside it.

Inside `wrapper`, `return` exits on the first success.
A bare `raise` inside `except` re-raises the exception being handled with its original traceback, which is why the last error comes out unchanged.

Catching `Exception` here is deliberately broad for a drill.
Real retry code should catch only the errors that are worth retrying, such as timeouts, and back off between attempts.

Rule of thumb: `@name` takes a function, `@name(...)` takes settings and returns something that takes a function.
