A set or dict first hashes the key to pick a bucket and only then compares candidates in that bucket with `==`.
If two equal objects hash differently, they land in different buckets, the `==` never happens, and you get duplicates and failed lookups.

When a class defines `__eq__` without `__hash__`, Python sets `__hash__ = None`, making instances unhashable on purpose rather than leaving the identity hash, which would break that contract.
Hashing `address.casefold()` gives the same hash to everything `__eq__` calls equal.
Hashing `address` as typed would let the set test pass sometimes and fail others.

The address must not change while an Email is in a set, or the stored hash goes stale.

Rule of thumb: hash the same normalized fields that `__eq__` compares, and nothing else.
