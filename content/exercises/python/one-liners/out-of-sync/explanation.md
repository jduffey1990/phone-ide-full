`a ^ b` builds a new set holding each element that is in `a` or `b` but not both.
It equals `(a - b) | (b - a)`, computed in one pass.
The result has no order, so `sorted` gives a list in a stable order.

Rule of thumb: `-` for "in mine, not yours", `^` for "in exactly one".
