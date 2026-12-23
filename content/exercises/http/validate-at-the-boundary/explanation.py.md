`isinstance(True, int)` is `True` because `bool` subclasses `int`, so the type check has to exclude `bool` explicitly.

A frozen dataclass makes the parsed object immutable, so no later code can quietly put back a bad value.
`ValueError` is the conventional exception for "right type of argument, unacceptable content".
