A set stores each element by its hash and compares candidates with `==`.
Tuples hash and compare in order, so `('api', 'db')` and `('db', 'api')` are two elements.
A `set` would ignore order but is mutable and therefore unhashable, so it cannot go inside another set.
`frozenset` is the immutable version: its hash is computed from its elements regardless of order, and two frozensets with the same elements are equal.

`tuple(sorted(link))` also works when the items are comparable.

Rule of thumb: unordered pair as a key means `frozenset`.
