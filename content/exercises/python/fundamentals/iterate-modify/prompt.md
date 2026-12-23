Topic: why removing from a list mid-loop skips items; build-new instead

WHAT YOU ARE WRITING
--------------------
    drop_cancelled(bookings) -> list

    `bookings` is a list of dicts, each with a "status". Return a NEW list
    containing only the bookings whose status is NOT "cancelled".

THE GOTCHA THIS DRILLS
----------------------
    The tempting buggy version:
        for b in bookings:
            if b["status"] == "cancelled":
                bookings.remove(b)      # BUG: mutating while iterating
    deleting shifts every later element left, so the loop's index skips the
    item now sitting in the deleted slot - adjacent cancels survive.

    The fix: don't mutate what you're iterating. Build a new list (a
    comprehension is cleanest) and leave the input alone.

REQUIREMENTS
------------
    - Return a NEW list; do NOT mutate the input list.
    - Keep original order of the survivors.

EXAMPLE
-------
    drop_cancelled([
        {"id": 1, "status": "ok"},
        {"id": 2, "status": "cancelled"},
        {"id": 3, "status": "cancelled"},
        {"id": 4, "status": "ok"},
    ]) == [{"id": 1, "status": "ok"}, {"id": 4, "status": "ok"}]
