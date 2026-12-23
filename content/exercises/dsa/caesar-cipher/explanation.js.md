`%` keeps the sign of the left operand, so `-1 % 26` is `-1`, not `25`.
The usual fix is `((n % 26) + 26) % 26`, which is always in the range 0 to 25.

`charCodeAt(0)` and `String.fromCharCode` convert between a character and its code: `A` is 65 and `a` is 97.
