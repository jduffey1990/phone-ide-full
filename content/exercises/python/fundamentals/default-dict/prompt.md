Topic: collections.defaultdict(float / int) to sum without key-existence checks

This one is already solved for you - it's the reference for the pattern the
other drills build on. Read it, then go do p02+ from scratch.

WHAT THIS FUNCTION DOES
-----------------------
    flatten_data(transactions) -> dict

    transactions is a list of dicts, each shaped like:
        {"id": 1, "status": "debit", "total": 75.00}

    Return a mapping of   status -> sum of every total with that status.

    The whole point: `defaultdict(float)` means the first time you touch a
    new status key it auto-creates 0.0, so `final[key] += amount` just works
    with NO `if key in final` guard.

EXAMPLE
-------
    flatten_data([
        {"status": "debit",  "total": 75.0},
        {"status": "credit", "total": 150.0},
        {"status": "debit",  "total": 10.0},
    ]) == {"debit": 85.0, "credit": 150.0}
