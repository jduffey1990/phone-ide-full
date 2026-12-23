A list is an iterable: each `iter(list)` creates a fresh iterator that starts at index 0.
A generator is its own iterator: `iter(gen)` returns the same object, with its position wherever it was left.
`min(readings)` reads the generator to the end, so `max` receives an exhausted iterator and raises `ValueError: max() arg is an empty sequence`.

`list(readings)` reads it once into memory, and lists can be iterated any number of times.
If the input is too big for memory, do a single pass that tracks both values.

Rule of thumb: if you loop over a parameter twice, assume it might be an iterator, and materialize it.
