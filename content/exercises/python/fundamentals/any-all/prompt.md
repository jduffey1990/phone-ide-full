Topic: short-circuit boolean checks; the empty-iterable gotcha

WHAT YOU ARE WRITING
--------------------
    validate(rows) -> bool

    `rows` is a list of dicts, each with an int "qty". Return True only if:
        - EVERY row has qty >= 0   (no negatives), AND
        - AT LEAST ONE row has qty > 0   (not all zero/empty)

THE PYTHONIC MOVE + GOTCHA
--------------------------
    all(...) and any() take a generator and short-circuit:
        no_negatives = all(r["qty"] >= 0 for r in rows)
        has_positive = any(r["qty"] > 0  for r in rows)
        return no_negatives and has_positive

    GOTCHA: on an EMPTY iterable, all(...) is True but any(...) is False.
    That's exactly why we also require has_positive - an empty `rows` returns
    False here, which is what we want.

REQUIREMENTS
------------
    - Return a bool.
    - Empty input -> False.

EXAMPLES
--------
    validate([{"qty": 1}, {"qty": 0}]) == True     # no negs, one positive
    validate([{"qty": 0}, {"qty": 0}]) == False    # no positive
    validate([{"qty": -1}, {"qty": 5}]) == False   # has a negative
    validate([]) == False
