Each `**mapping` in a call adds its pairs to the keyword arguments one by one, and the call machinery raises `TypeError: got multiple values for keyword argument` the moment a name repeats.
It does not apply "later wins" the way a dict display does.

`{**defaults, **kwargs}` is a dict display, which does let later keys win, so it builds one merged dict that is then unpacked once.
It is a new dict per call, so an override never leaks into `defaults`, which `defaults.update(kwargs)` would do.

`functools.partial(request, timeout=30)` behaves the same way and is the stdlib answer when you do not need custom logic.

Rule of thumb: merge keyword dicts in a display, then unpack once.
