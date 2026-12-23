`a.map` always produces `a.length` items.
Past the end of `b`, `b[i]` reads a missing index, which is `undefined`, so you get pairs like `[2, undefined]` instead of an error.

Taking the shorter length up front means every index you read exists in both lists.
Python's `zip` stops at the shorter input for the same reason.

Rule of thumb: when two lists drive one loop, decide the length from both.
