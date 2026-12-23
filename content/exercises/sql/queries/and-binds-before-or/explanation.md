The parser groups `AND` before `OR`, the same way it does `*` before `+`.
So the original filter is really `category = 'Gear' OR (category = 'Apparel' AND price_cents < 5000)`.
Every Gear product passes the first half on its own, so the $80 Bear Canister gets in without its price ever being checked.

Parentheses around the `OR` make the price apply to both categories.
`category IN ('Gear', 'Apparel') AND price_cents < 5000` says the same thing with no `OR` at all.

Rule of thumb: whenever `AND` and `OR` share a `WHERE`, write the parentheses even when the default happens to be right.
