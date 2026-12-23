Topic: & (intersection), - (difference), and dedup-via-set

WHAT YOU ARE WRITING
--------------------
    compare_rosters(before, after) -> dict

    `before` and `after` are lists of names (possibly with duplicates).
    Return a dict describing the change from before -> after:
        {
          "shared":  names in BOTH      (sorted),
          "added":   names only in after (sorted),
          "removed": names only in before (sorted),
        }

THE PYTHONIC MOVE
-----------------
    Convert to sets, then use set algebra:
        a, b = set(before), set(after)
        shared  = a & b      # intersection
        added   = b - a      # in after, not before
        removed = a - b      # in before, not after
    Then sorted(...) each one to get stable, list output.

REQUIREMENTS
------------
    - Each value is a SORTED list.
    - Duplicates within an input collapse (that's what set() is for).
    - Empty inputs -> all three lists empty.

EXAMPLE
-------
    compare_rosters(["a", "b", "c"], ["b", "c", "d"]) == {
        "shared":  ["b", "c"],
        "added":   ["d"],
        "removed": ["a"],
    }
