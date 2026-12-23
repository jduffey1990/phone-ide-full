`Intl.ListFormat` stores four patterns per locale and style: one for two items, and a start, middle and end pattern for three or more.
For `en-US` conjunction, two items use `{0} and {1}`, and longer lists use `{0}, {1}` in front and `{0}, and {1}` at the end, which is where the serial comma comes from.
Hand-rolled versions usually get the two-item case wrong because they apply the long-list end pattern to it.

The same call in `en-GB` drops the serial comma, and `type: "disjunction"` gives `or`.

Rule of thumb: if the output is a sentence a person reads, let the locale data assemble it.
