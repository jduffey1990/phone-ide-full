`CASE` checks its `WHEN` branches top to bottom and stops at the first one that is true.
A $120 Rain Shell is also `>= 2000`, so if the `mid` branch comes first it wins and `premium` is never reached.

With thresholds that overlap like this, put the strictest condition first.
Then each later branch can assume every earlier one was false, which is why `mid` does not need `AND price_cents < 5000`.

If no branch matches and there is no `ELSE`, the result is `NULL`, which is a common source of blank labels.

Rule of thumb: read a `CASE` as an if / else-if chain, and order it the same way you would in code.
