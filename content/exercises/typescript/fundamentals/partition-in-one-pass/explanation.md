`[T[], T[]]` is a tuple type: at runtime it is just a two-element array, and the type records what sits at each position.
The caller writes `const [evens, odds] = partition(...)` and names the halves at the call site, with no wrapper object.

Two filters would be shorter, but each walks the array and calls `test`, so the predicate runs twice per item.
That costs double when the predicate is expensive, and gives wrong answers when it is not pure: a predicate that hits a cache, consumes a token, or reads a clock can say yes the first time and no the second, putting an item in both lists or neither.
One loop that pushes into one of two arrays calls it exactly once.

Rule of thumb: return a tuple when the results are positional and always used together; return an object once there are three or more, or when the order is not obvious.
