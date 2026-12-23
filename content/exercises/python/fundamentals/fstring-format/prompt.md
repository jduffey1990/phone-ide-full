Topic: width, alignment (<, >), and fixed decimals (.2f)

WHAT YOU ARE WRITING
--------------------
    format_receipt(items) -> list[str]

    `items` is a list of (name, price) tuples: [("kayak", 12.5), ("hike", 8.0)]
    Return one formatted line per item where:
        - the name is LEFT-aligned in a field 8 characters wide
        - the price is RIGHT-aligned in a field 7 wide, with exactly 2 decimals

    Use this exact format spec:  f"{name:<8}{price:>7.2f}"

THE PYTHONIC MOVE
-----------------
    Inside an f-string, `:<8` left-pads to width 8, `:>7` right-aligns to
    width 7, and `.2f` forces two decimal places. Combine: `:>7.2f`.

REQUIREMENTS
------------
    - One string per item, in the same order.
    - Empty input -> [].

EXAMPLE
-------
    format_receipt([("kayak", 12.5)]) == ["kayak     12.50"]
    #                                      ^^^^^^^^ "kayak" + 3 spaces = 8
    #                                              ^^^^^^^ "  12.50" right in 7
