Topic: defaultdict(lambda: defaultdict(int)) for two-level grouping

WHAT YOU ARE WRITING
--------------------
    group_pax(bookings) -> dict

    bookings is a list of dicts, each shaped like:
        {"day": "Mon", "tour": "kayak", "pax": 3}
      ("pax" = number of passengers on that booking.)

    Return a TWO-LEVEL mapping:
        day -> tour -> total pax for that (day, tour) pair

    So you are summing `pax`, grouped first by day, then by tour inside the day.

THE PYTHONIC MOVE
-----------------
    Use a defaultdict whose default factory is ITSELF a defaultdict:

        totals = defaultdict(lambda: defaultdict(int))

    Now `totals[day][tour] += pax` works even when neither the day nor the
    tour has been seen before - the outer lambda builds a fresh inner
    defaultdict(int), and the inner one defaults missing tours to 0.

REQUIREMENTS
------------
    - Sum the "pax" values; do not just count bookings.
    - It is fine to return the nested defaultdict as-is (tests compare by
      value, and defaultdict == dict when contents match).
    - Empty input -> empty mapping.

EXAMPLE
-------
    group_pax([
        {"day": "Mon", "tour": "kayak", "pax": 3},
        {"day": "Mon", "tour": "kayak", "pax": 2},
        {"day": "Mon", "tour": "hike",  "pax": 4},
        {"day": "Tue", "tour": "kayak", "pax": 1},
    ]) == {
        "Mon": {"kayak": 5, "hike": 4},
        "Tue": {"kayak": 1},
    }
