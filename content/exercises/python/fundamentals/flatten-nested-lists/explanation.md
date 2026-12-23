A generator that meets a list calls itself on it and passes every result up with `yield from`.
Anything else is yielded as it is.
Testing `isinstance(item, list)` rather than 'is iterable' is what keeps strings whole.
