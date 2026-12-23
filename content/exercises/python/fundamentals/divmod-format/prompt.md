Topic: split a total into units in one call; pad numbers in f-strings

WHAT YOU ARE WRITING
--------------------
    format_duration(seconds) -> str

    `seconds` is a non-negative int. Return it as "Hh MMm SSs" where minutes
    and seconds are ZERO-PADDED to two digits and hours are NOT padded:
        3725 -> "1h 02m 05s"

THE PYTHONIC MOVES
------------------
    1. divmod(a, b) returns (a // b, a % b) in ONE call:
           minutes, secs = divmod(seconds, 60)
           hours,   mins = divmod(minutes, 60)
    2. Zero-pad inside the f-string with :02d:
           f"{hours}h {mins:02d}m {secs:02d}s"

REQUIREMENTS
------------
    - Hours can be any size (no padding, no cap).
    - 0 -> "0h 00m 00s".

EXAMPLE
-------
    format_duration(3725) == "1h 02m 05s"
    format_duration(59)   == "0h 00m 59s"
