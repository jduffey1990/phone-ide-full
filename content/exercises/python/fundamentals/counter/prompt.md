Topic: count occurrences fast, then rank with a deterministic tiebreak

WHAT YOU ARE WRITING
--------------------
    top_tours(names, n) -> list[tuple[str, int]]

    `names` is a list of tour-name strings (with repeats):
        ["kayak", "hike", "kayak", "bike", "hike", "kayak"]
    `n` is how many of the most-frequent tours to return.

    Return a list of (name, count) tuples for the top `n` tours, ordered:
        1. by count  DESCENDING
        2. ties broken by name  ASCENDING (alphabetical)

THE PYTHONIC MOVE + THE GOTCHA
------------------------------
    Counter(names) builds {name: count} in one line. BUT:

        Counter.most_common() breaks COUNT TIES by INSERTION ORDER, not
        alphabetically. That's non-deterministic-looking and usually not
        what an interviewer wants.

    So don't lean on most_common() for ties. Sort the counter's items with an
    explicit tuple key (same negate-the-number trick as the sorting drill):

        counts = Counter(names)
        ranked = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))
        return ranked[:n]

REQUIREMENTS / EDGE CASES
-------------------------
    - Each element is (name, count).
    - n larger than the number of distinct tours -> just return them all
      (slicing past the end is safe, no error).
    - n == 0 -> []. Empty names -> [].

EXAMPLE
-------
    top_tours(["kayak", "hike", "kayak", "bike", "hike", "kayak"], 2)
        == [("kayak", 3), ("hike", 2)]

    # tie example: bike & hike both 1 -> alphabetical -> bike first
    top_tours(["bike", "hike"], 2) == [("bike", 1), ("hike", 1)]
