The class body runs once, top to bottom, like a function body.
`id: int = next(_ids)` calls `next` right then and stores the value `1` as the class-level default, and the generated `__init__` uses that same stored value for every instance.

`field(default_factory=...)` stores a callable instead, and the generated `__init__` calls it each time no value is passed.
This is the same rule that makes `@dataclass` reject `tags: list = []` outright: a default is one object, a factory makes new ones.
The common real bug is `created: datetime = datetime.now()`, which stamps every row with the import time.

Rule of thumb: anything computed or mutable as a field default goes in `default_factory`.
