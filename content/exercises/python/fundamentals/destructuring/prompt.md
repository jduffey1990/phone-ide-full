Topic: `head, *rest = seq` star-unpacking  +  `{**a, **b}` dict merge

WHAT YOU ARE WRITING
--------------------
    summarize(row, defaults) -> dict

    `row` is a list whose FIRST element is a name (str) and whose remaining
    elements are integer scores, e.g.:
        ["alice", 90, 85, 77]

    `defaults` is a dict of baseline fields every summary should start with,
    e.g.:
        {"team": "unknown", "passed": False}

    Return a single dict built by MERGING defaults with computed fields:
        {
          ...all keys from defaults...,
          "name":  <the name>,
          "avg":   <average of the scores, as a float>,
          "passed": <True if avg >= 60 else False>,   # OVERRIDES defaults
        }

THE TWO PYTHONIC MOVES (use both)
---------------------------------
    1. Star-unpack the list to split head from tail in ONE line:
           name, *scores = row
       Now `scores` is a list of the numbers (possibly empty).

    2. Build the result with dict-unpacking so your computed keys override
       the defaults:
           {**defaults, "name": name, "avg": avg, "passed": passed}
       (Keys later in the literal win, so "passed" here beats defaults["passed"].)

REQUIREMENTS / EDGE CASES
-------------------------
    - Do NOT mutate `defaults` - return a NEW dict. (`{**defaults, ...}` does
      this for you; `defaults.update(...)` would mutate the caller's dict.)
    - "avg" must be a float. A row with a name but NO scores has avg 0.0 and
      passed False (don't divide by zero).

EXAMPLE
-------
    summarize(["alice", 90, 85, 77], {"team": "unknown", "passed": False}) == {
        "team": "unknown",
        "passed": True,
        "name": "alice",
        "avg": 84.0,
    }
