`request.GET` is a `QueryDict` of strings typed by whoever sent the request.
`int("abc")` raises `ValueError`, and an unhandled exception in a view is a 500 and an error report, for input any visitor can type.
`size=100000` is worse: the query runs with `LIMIT 100000` and the serializer builds a response the size of the table.
A negative page gives a negative `OFFSET`, which PostgreSQL rejects with an error.

So each parameter goes through the same three steps: parse with a fallback, apply the default, clamp to the allowed range.
Django's `Paginator.get_page()` does this for page numbers: a non-integer gives page 1 and a page past the end gives the last page.

Rule of thumb: nothing from the query string reaches SQL until it has a type, a default, and a range.
