`rate_limit(3)` runs once and returns a decorator, which runs once per decorated function and returns the wrapper.
The counter lives in that middle layer, so each decorated function gets its own, and the wrapper keeps it alive as a closure.
A closure can read an outer variable but not rebind it without `nonlocal`, so the counter is a one item list that is mutated instead.
`functools.wraps` copies the name and docstring onto the wrapper.
