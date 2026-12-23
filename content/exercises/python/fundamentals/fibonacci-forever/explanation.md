The generator keeps two numbers and, on each pass of an endless loop, yields the first and slides the pair forward with one simultaneous assignment.
`itertools.islice(it, n)` takes the first n items and then stops asking, which is the only safe way to cut an infinite generator.
Each call to `fibonacci()` makes a new generator with its own `a` and `b`.
