`@dataclass` generates `__eq__` comparing the fields as a tuple, and, following the language rule for classes that define `__eq__`, sets `__hash__` to `None`.
A mutable object hashed by value could change after being stored and end up in the wrong bucket.

`frozen=True` makes the generated `__setattr__` and `__delattr__` raise `FrozenInstanceError`, and with that guarantee the decorator also generates `__hash__` from the same fields.
`unsafe_hash=True` would add the hash without the immutability, which is exactly the stale-bucket risk.

Rule of thumb: value objects used as keys are `frozen=True`.
