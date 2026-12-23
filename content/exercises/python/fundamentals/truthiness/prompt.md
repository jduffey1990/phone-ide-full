Topic: falsy values and `value or fallback`; its sharp edge with 0/""

WHAT YOU ARE WRITING
--------------------
    or_default(value, fallback) -> value or fallback

    Return `value` if it is "truthy", otherwise return `fallback`.

THE PYTHONIC MOVE + THE SHARP EDGE
----------------------------------
    Python objects are truthy/falsy on their own. Falsy: None, False, 0, 0.0,
    "" (empty string), [] {} () (empty containers). Everything else is truthy.
    The idiom collapses to one expression:
        return value or fallback

    SHARP EDGE (explain this in an interview): `or` triggers the fallback for
    ANY falsy value, so or_default(0, 99) returns 99 - even though 0 might be a
    perfectly valid value you wanted to keep. When 0 / "" / [] are legitimate,
    you must test `value is None` instead. Here, the falsy-means-fallback
    behavior is exactly what we want.

REQUIREMENTS
------------
    - Truthy value -> return value; falsy value -> return fallback.

EXAMPLES
--------
    or_default("hi", "n/a") == "hi"
    or_default("",   "n/a") == "n/a"
    or_default(0,    99)    == 99
    or_default([1],  [])    == [1]
