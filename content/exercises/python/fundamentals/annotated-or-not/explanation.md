The decorator reads `cls.__annotations__`, which only contains names written as `name: type`.
`qty = 1` has no annotation, so it is a plain class attribute: not a field, not in `__init__`, and the second positional argument has nowhere to go.

`qty: int = 1` is a field with a default.
`TAX_RATE: float = 0.08` would be a field too, a third constructor argument.
`ClassVar[...]` is the one annotation the decorator checks for and skips, so the name stays a class constant that is visible in type checkers.

Rule of thumb: in a dataclass the annotation is what makes a field, and `ClassVar` is the opt-out.
