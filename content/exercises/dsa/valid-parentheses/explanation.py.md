`list.pop()` on an empty list raises `IndexError`, so check `not stack` before popping: `")"` must return `False`, not crash.
An empty list is falsy, so the final answer is `not stack`.
