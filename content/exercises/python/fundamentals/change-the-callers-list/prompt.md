`drop_blank(lines)` should remove blank lines, empty or only whitespace, from the caller's list in place and return `None`.
It currently has no visible effect at all.

`lines = ['a', '  ', 'b']`, then `drop_blank(lines)` leaves `lines` as `['a', 'b']`.
