`get_or_create_user` returns `(user, created)`.

Two signup requests for the same new email can arrive together, and right now one of them crashes with `IntegrityError`.
Make both succeed: one creates the user, the other gets that same user with `created` `False`.

`users.get(email)` returns the row or `None`.
`users.insert(email)` returns the new row, or raises `IntegrityError` if the email is taken: the table has a unique constraint on it.
Each call is a round trip, and other requests run while you wait.
