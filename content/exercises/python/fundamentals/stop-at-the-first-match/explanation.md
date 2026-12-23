The list comprehension runs the whole loop before `first_error` sees a single result, so it reads every line, and on an endless stream it never finishes.

`(line for line in lines if ...)` builds a generator object and runs nothing yet.
Each `next()` resumes it until it yields one value and then suspends it again.
`next(gen, None)` asks for exactly one value, and returns `None` instead of raising `StopIteration` when the generator ends empty.
The generator is then dropped, and the rest of the stream is never touched.

Rule of thumb: "first X that matches" is `next(genexp, default)`, not a list and `[0]`.
