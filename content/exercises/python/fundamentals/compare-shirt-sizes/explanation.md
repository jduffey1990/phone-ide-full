For `a > b`, Python tries `a.__gt__(b)`, and if that returns `NotImplemented` it tries the reflection `b.__lt__(a)`, which exists, so `>` works by accident.
`a <= b` reflects to `b.__ge__(a)`, and neither `__le__` nor `__ge__` exists, so it raises.
Python never derives `<=` from `<` and `==` on its own.

`@functools.total_ordering` looks at which ordering method the class defines and adds the missing ones in terms of it and `__eq__`, for example `__le__` as `self < other or self == other`.
Returning `NotImplemented` for foreign types lets Python raise a proper `TypeError` or try the other operand.

The generated methods cost an extra call each, which only matters in very hot sorts.
A `@dataclass(order=True)` is the alternative when ordering by fields is right.

Rule of thumb: write `__eq__` and `__lt__`, decorate with `total_ordering`.
