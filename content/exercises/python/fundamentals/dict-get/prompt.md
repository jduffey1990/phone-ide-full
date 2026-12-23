Topic: accumulate into a plain dict using .get(key, 0)

WHAT YOU ARE WRITING
--------------------
    tally(pairs) -> dict

    `pairs` is a list of (key, amount) tuples:
        [("a", 1), ("b", 2), ("a", 3)]
    Return a plain dict summing the amounts per key:
        {"a": 4, "b": 2}

    This is the SAME result shape as the defaultdict drill (p01), but here you
    must do it with a regular dict - the interview version of "what if you
    can't / don't want to import defaultdict".

THE PYTHONIC MOVE
-----------------
    dict.get(key, default) returns the default when the key is missing WITHOUT
    inserting it, so you can accumulate safely:
        totals[key] = totals.get(key, 0) + amount

REQUIREMENTS
------------
    - Return a plain dict.
    - Empty input -> {}.

EXAMPLE
-------
    tally([("a", 1), ("b", 2), ("a", 3)]) == {"a": 4, "b": 2}
