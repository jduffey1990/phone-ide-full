An `except ValueError` clause applies to every statement in its `try` block, including everything those statements call, however deep.
`int("two")` and `take` running short both raise `ValueError`, and the handler cannot tell them apart.

The `else` block runs only when the `try` block finished without raising, and it is outside the handler's reach.
Moving the `take` call there leaves exactly one line guarded: the one whose failure means "bad input".

Rule of thumb: keep `try` blocks to the single operation whose failure you are handling, and put the follow-up work in `else`.
