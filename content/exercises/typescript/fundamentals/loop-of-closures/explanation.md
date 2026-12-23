A closure does not copy values; it keeps a reference to the variable binding (the environment record) it was created in.

`var` is function-scoped, so the whole loop has one `i`.
All three arrows point at that same binding, and by the time anyone calls them the loop has finished and left it at `3`.

`let` in a `for` header is special-cased by the spec: each iteration gets a fresh binding, initialized from the previous iteration's value before the increment runs.
Each arrow captures the binding of the iteration that created it, so they see `0`, `1` and `2`.

Rule of thumb: never `var`.
When you see "all my callbacks see the last value", look for a variable shared across iterations, including one declared outside the loop.
