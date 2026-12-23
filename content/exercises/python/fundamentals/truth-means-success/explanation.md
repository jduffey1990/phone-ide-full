`if x:` calls `bool(x)`, which looks up `type(x).__bool__`.
If the class has none, it looks up `__len__` and treats a length of 0 as false.
If it has neither, the object is always true.

That fallback is why empty lists and dicts are falsy, and why any class that defines `__len__` for some other reason inherits "empty means false" without asking for it.
Defining `__bool__` takes priority over `__len__`, so the truth value can mean something else while `len()` keeps working.

Rule of thumb: if a class has a length that is not "how full it is", give it an explicit `__bool__`, or tell callers to test `is not None`.
