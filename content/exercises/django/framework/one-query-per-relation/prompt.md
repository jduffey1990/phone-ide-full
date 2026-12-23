This renders a page of 50 books with 50 calls to `load_authors`, and each call is a database query.

Make it one call for the whole page, however many books there are, and no call when there is nothing to look up.

The result stays as it is: one `{"title", "author"}` dict per book, in book order.
`load_authors(ids)` takes a list of ids and returns `{id: name}` for the ones it found.
A book with `author_id` `None` has no author, so its `author` is `None`.
