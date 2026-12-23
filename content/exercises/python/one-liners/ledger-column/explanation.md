Everything after the colon in an f-string field is handed to the value's `__format__`, which for floats reads the spec left to right: `[[fill]align][sign][width][,][.precision][type]`.
`>` right-aligns, `12` is the minimum width, `,` inserts a comma every three digits, `.2` is the precision and `f` is fixed point.
The width counts the whole result, sign and commas included, and is a minimum, so a longer number is never cut.

Rule of thumb: alignment and width before the comma, precision and type after it.
