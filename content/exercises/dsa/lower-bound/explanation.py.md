`bisect.bisect_left` is this function for items that compare with `<`; since Python 3.10 it takes a `key` function for records.
A two-argument compare function is the older style, which `functools.cmp_to_key` adapts for `sorted`.
