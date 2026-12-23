Topic: why int(price*100) is WRONG for money, and round() is right

WHAT YOU ARE WRITING
--------------------
    to_cents(prices) -> list[int]

    `prices` is a list of float dollar amounts: [1.10, 0.07, 19.99]
    Return each amount converted to an integer number of CENTS:
        [110, 7, 1999]

THE GOTCHA
----------
    Floats are binary, so 1.15 is really stored as 1.149999999999999911.
        int(1.15 * 100)  -> 114   # int() TRUNCATES toward zero -> off by one!
        round(1.15 * 100) -> 115   # round() to nearest -> correct
    Use round() (it returns an int when called with no ndigits).

REQUIREMENTS
------------
    - Return a list of ints.
    - Empty input -> [].

EXAMPLE
-------
    to_cents([1.10, 0.07, 19.99]) == [110, 7, 1999]
