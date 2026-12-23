Pair each player with their score as a dict.
If the lists have different lengths something upstream is broken: raise `ValueError` instead of dropping anyone.

`(['ann', 'bo'], [7, 9])` gives `{'ann': 7, 'bo': 9}`.

One line, no `if`.
