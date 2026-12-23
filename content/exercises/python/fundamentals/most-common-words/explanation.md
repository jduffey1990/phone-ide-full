`Counter` is a dict subclass for counting, and `most_common()` returns (word, count) pairs from highest count to lowest.
Ties stay in the order they were first counted, so the result is stable.
Wrapping it in `dict()` keeps that order, because dicts remember insertion order.
`.split()` with no argument treats any run of whitespace as one separator.
