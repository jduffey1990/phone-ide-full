JavaScript has no heap in its standard library.
The stub carries a small binary heap class with `push`, `pop`, `peek` and `size`, so the exercise stays about how to use one.
Its constructor takes `less(a, b)`, and whichever item `less` puts first is the one on top, the one `pop` removes.
Here `less` is plain `a < b`, which puts the smallest on top.
