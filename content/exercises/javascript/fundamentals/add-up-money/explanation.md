A JavaScript number is a 64-bit IEEE 754 double: a 52-bit binary fraction scaled by a power of two.
0.1 in binary is 0.000110011001100... repeating forever, so what is stored is the nearest double, a hair above 0.1.
0.2 is off the same way, and their sum lands on a different double than the one nearest 0.3, which prints as `0.30000000000000004`.

Every integer up to 2^53 is stored exactly.
Converting each price to whole cents, with `Math.round` absorbing the tiny representation error, makes every addition exact; divide once at the end.

Rule of thumb: compute money in integer cents (or a decimal type on the server, like Postgres `numeric`).
`toFixed` is for display only: it rounds the text, not the value you keep adding to.
