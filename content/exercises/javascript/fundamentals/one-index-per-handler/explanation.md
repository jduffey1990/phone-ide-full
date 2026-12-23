`var` is scoped to the whole function, so the loop has exactly one `i`, living in the function's environment.
Each arrow closes over that environment, not over the value `i` had when the arrow was created.
By the time anyone calls a handler the loop has finished, and that single `i` is `3`.

`let` in a `for` header is special-cased by the spec: before each iteration the engine creates a new environment record and copies the current value of `i` into it.
Each arrow captures a different record, so each sees the value from its own iteration.

Rule of thumb: never `var`.
Old code worked around this with an IIFE, `(function (j) { ... })(i)`, which made a new scope by hand.
