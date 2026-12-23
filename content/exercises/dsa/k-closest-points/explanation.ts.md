JavaScript has no heap in its standard library.
The stub carries a small binary heap class with `push`, `pop`, `peek` and `size`, so the exercise stays about how to use one.
Its constructor takes `less(a, b)`, and whichever item `less` puts first is the one on top, the one `pop` removes.
To keep the farthest point on top, pass a `less` that says "a is farther than b".
The class is still called a min-heap, but the comparison decides what "min" means.
