A `for` target is an assignment target, and assignment targets can be nested.
`sku, (qty, price)` first unpacks the outer 2-tuple, then unpacks its second element into two more names.
If the shape does not match, it raises `ValueError` right there, which is a useful check on the data.

The same works in plain assignment: `name, (lat, lng) = row`.

Rule of thumb: mirror the data's shape in the target instead of indexing with `[1][0]`.
