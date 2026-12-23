An `ExceptionGroup` is a tree: its `.exceptions` can hold plain exceptions and other groups.
A normal `except NotFound` never matches it, because the group itself is not a `NotFound`, and `except ExceptionGroup` matches the whole tree including the errors you meant to let through.

`except* NotFound as group` calls `split(NotFound)` on the raised group.
That walks the whole tree and builds two new groups with the same nesting: one with every `NotFound` leaf, bound to `group`, and one with everything else.
After the handler runs, the "everything else" group is re-raised automatically if it is not empty.

Since `group` keeps the original nesting, reading its leaves needs a small recursive walk (`group.exceptions` alone misses the nested `cy`).

`return` is not allowed inside an `except*` block, because other `except*` clauses may still need to run, so the names go into a variable.

Rule of thumb: when code under a `TaskGroup` can fail, handle by type with `except*` and let the rest propagate.
