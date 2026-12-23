`sortBy(items, keys)` returns a sorted copy: by the first key, then by the second key among ties, and so on.

`compare(x, y)` is provided: it returns a negative number when `x` sorts first, a positive number when `y` does, and zero for a tie.

With `keys = ["last", "first"]`, Ada Byron comes before Ada Lovelace, which comes before Grace Lovelace.
