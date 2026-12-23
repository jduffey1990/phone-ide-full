Accessing a `staticmethod` through a class gives back the plain function, so `Fee.parse` runs code that names `Money` directly, and `Money(...)` is what it builds.

`classmethod` is a descriptor that binds the function to the class it was accessed through: `Fee.parse("...")` calls `parse(Fee, "...")`, so `cls(...)` constructs a `Fee`.
That is how `dict.fromkeys` and `datetime.fromisoformat` return subclasses.

Rule of thumb: alternate constructors are classmethods that end with `cls(...)`.
Static methods are for helpers that need neither the instance nor the class.
