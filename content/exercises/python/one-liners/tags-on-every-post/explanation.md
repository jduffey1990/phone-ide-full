`set.intersection(*others)` takes any number of iterables, not only sets, and keeps the elements of the starting set that are in all of them.
`*posts[1:]` unpacks the remaining lists into separate arguments, and with no remaining lists it is just a copy of the first set.

`set.intersection(*map(set, posts))` works too, but it raises on an empty `posts` because there is no first set to call it on.

Rule of thumb: start from the first collection as a set and intersect with the rest in one call.
