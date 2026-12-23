Topic: sorted(d.items(), key=...) then pull the keys

WHAT YOU ARE WRITING
--------------------
    rank_by_value(scores) -> list[str]

    `scores` is a dict of name -> score:
        {"alice": 5, "bob": 9, "cara": 5}
    Return the names ordered by:
        1. score DESCENDING
        2. ties broken by name ASCENDING (alphabetical)

THE PYTHONIC MOVE
-----------------
    Dicts aren't sorted, but `d.items()` gives (key, value) pairs you can sort.
    Use the negate-the-number tuple-key trick (same as drill p04):
        sorted(scores.items(), key=lambda kv: (-kv[1], kv[0]))
    Then list-comprehend out just the names.

REQUIREMENTS
------------
    - Return a list of names (strings).
    - Empty dict -> [].

EXAMPLE
-------
    rank_by_value({"alice": 5, "bob": 9, "cara": 5}) == ["bob", "alice", "cara"]
    #  bob 9 first; alice & cara tie at 5 -> alphabetical -> alice, cara
