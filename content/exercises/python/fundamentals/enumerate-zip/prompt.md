Topic: iterate with an index AND pair two parallel lists, no manual counter

WHAT YOU ARE WRITING
--------------------
    leaderboard(names, scores) -> list[str]

    `names`  is a list of strings:  ["alice", "bob", "cara"]
    `scores` is a list of ints:     [90, 88, 95]   (same length, same order)

    Return a list of formatted rank strings, ONE per competitor, shaped:
        "{rank}. {name} ({score})"
    where rank starts at 1.

    For the example above:
        ["1. alice (90)", "2. bob (88)", "3. cara (95)"]

    NOTE: do NOT sort. Rank is just position in the given order (1-based).

THE TWO PYTHONIC MOVES (use both)
---------------------------------
    1. zip() walks the two parallel lists together - no `names[i]` indexing:
           for name, score in zip(names, scores): ...
    2. enumerate(..., start=1) gives you the 1-based rank for free - no
       `rank = 0; rank += 1`:
           for rank, (name, score) in enumerate(zip(names, scores), start=1):
               ...

    The whole thing fits in one list comprehension if you like.

REQUIREMENTS / EDGE CASES
-------------------------
    - Assume the two lists are the same length.
    - Empty inputs -> [].
    - Use an f-string for the formatting.
