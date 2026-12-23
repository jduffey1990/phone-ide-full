`prices(text)` returns every dollar amount in the text, as numbers.

`prices("Lunch $12.50, tip $3, table 7")` is `[12.5, 3]`.

A number with no `$` right before it is not a price.
