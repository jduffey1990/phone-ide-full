In the ORM, `book.author` on a book whose author is not loaded runs `SELECT ... FROM author WHERE id = %s` right there, lazily, on attribute access.
In a loop over 50 books that is 1 query for the books plus 50 for the authors: the N+1 problem.
Each query is cheap, but each is a network round trip, and the count grows with the page.

`prefetch_related("author")` does what you just wrote: after the books query it collects the distinct non-null `author_id`s, runs one `SELECT ... WHERE id IN (...)`, and attaches the results in Python.
`select_related("author")` takes the other route for single-valued relations and adds a `JOIN` to the books query, so it is one query total.
Both skip the lookup when there is nothing to fetch.

Rule of thumb: in a list view, count queries per page, not per row. `assertNumQueries` in tests keeps the number from creeping back up.
