Topic: group only CONSECUTIVE equal items (run-length encoding)

WHAT YOU ARE WRITING
--------------------
    group_consecutive(seq) -> list[tuple]

    Collapse `seq` into runs of CONSECUTIVE equal values, returning a list of
    (value, run_length) tuples:
        ["a", "a", "b", "a"] -> [("a", 2), ("b", 1), ("a", 1)]

    Note the trailing "a" is its OWN group - it is not merged with the earlier
    "a"s, because they are not adjacent.

THE PYTHONIC MOVE + THE FAMOUS GOTCHA
-------------------------------------
    itertools.groupby yields (key, group_iterator) for each RUN of equal
    adjacent keys:
        from itertools import groupby
        return [(key, len(list(grp))) for key, grp in groupby(seq)]

    THE GOTCHA: groupby only groups ADJACENT equal items. If you wanted to
    count TOTAL occurrences regardless of position, you'd have to sort(seq)
    first (or use Counter). Here we WANT the run-based behavior, so do NOT
    sort.

    Second subtlety: each `grp` is a one-shot iterator - consume it (len(list(
    grp))) before the next iteration or it's gone.

REQUIREMENTS
------------
    - Output is a list of (value, count) tuples, one per run.
    - Empty input -> [].

EXAMPLE
-------
    group_consecutive(["a", "a", "b", "a"]) == [("a", 2), ("b", 1), ("a", 1)]
    group_consecutive([1, 1, 1]) == [(1, 3)]
