`[...new Set(ids)]` dedupes and keeps first-seen order.
`Promise.all` over the mapped ids starts every request before awaiting any.
`{ ...post, author }` builds a new object, which is what leaves the input untouched.
