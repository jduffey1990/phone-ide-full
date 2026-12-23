A `next` URL moves the pagination logic to the server.
It can encode an offset, a cursor that points just past the last row you saw, or a signed token; the client does not need to know which.
Building the next URL yourself couples the client to one scheme and breaks the day the server switches to cursors.

`next` is also the only reliable end signal.
Result counts are not: a server may return a short or empty page because it filtered rows after slicing, because of permissions, or because of a page size cap lower than you asked for.
`null` means "nothing after this", and nothing else does.

Rule of thumb: when the server gives you a link, the loop is "while there is a URL: get it, keep the results, move to its `next`".
