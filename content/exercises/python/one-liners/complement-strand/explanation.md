`str.maketrans("ATCG", "TAGC")` builds a dict from code point to code point: `A` to `T`, `T` to `A`, and so on.
`translate` walks the string once and looks each original character up in that table, so every character is mapped from its original value.

Chained replacements see each other's output.
`"AT".replace("A", "T")` gives `"TT"`, and the following `.replace("T", "A")` then turns both into `"AA"`.

Rule of thumb: when replacements overlap or swap, map characters in one pass instead of chaining.
