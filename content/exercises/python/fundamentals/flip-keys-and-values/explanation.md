`.items()` yields (key, value) pairs, and the comprehension builds a new dict from them in the opposite order.
If two keys share a value, the later one wins, because dict keys are unique.
