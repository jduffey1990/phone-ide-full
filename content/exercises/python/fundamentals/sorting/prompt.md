Topic: key= functions, tuple keys, and why reverse=True can't do everything

WHAT YOU ARE WRITING
--------------------
    rank_tours(tours) -> list[str]

    `tours` is a list of dicts, each shaped like:
        {"name": "kayak", "bookings": 12, "rating": 4.5}

    Return a list of the tour NAMES, ranked:
        1. by bookings  DESCENDING  (most-booked first)
        2. ties broken by name  ASCENDING  (alphabetical: "a" before "z")

THE GOTCHA THIS DRILLS
----------------------
    You want one field descending and another ascending. `reverse=True`
    reverses the WHOLE sort, so it can't give you "bookings down, name up".

    The pythonic trick: a tuple key where you NEGATE the numeric field to
    flip just that one direction, and leave the string ascending:

        sorted(tours, key=lambda t: (-t["bookings"], t["name"]))

    Then pull out the names. Negating only works for numbers - that's exactly
    why it's the clean answer for the numeric field while name stays normal.

REQUIREMENTS
------------
    - Return a NEW list of names (strings), not the dicts.
    - Do not mutate the input list.
    - Empty input -> [].

EXAMPLE
-------
    rank_tours([
        {"name": "hike",  "bookings": 5,  "rating": 4.9},
        {"name": "kayak", "bookings": 12, "rating": 4.5},
        {"name": "bike",  "bookings": 12, "rating": 4.1},
    ]) == ["bike", "kayak", "hike"]
    #        ^^^^^ bike & kayak both have 12 bookings -> alphabetical -> bike first
    #              hike has fewer bookings -> last

BONUS GOTCHA (tested separately, no extra function needed - just KNOW it):
    list.sort() sorts IN PLACE and returns None. `x = mylist.sort()` makes
    x be None. Use sorted(...) when you need a returned value.
