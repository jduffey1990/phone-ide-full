`views = post.views; post.views = views + 1; post.save()` is three steps, and the database only sees the last one: `UPDATE post SET views = 1, ... WHERE id = 1`.
Ten requests that all read `0` before any of them writes all write `1`.
`save()` makes it worse by writing every field from the Python object, so it can also overwrite other columns another request just changed.

`Post.objects.filter(pk=pk).update(views=F("views") + 1)` sends `UPDATE post SET views = views + 1 WHERE id = 1`.
The addition happens inside the database while it holds the row lock, so the ten updates queue on the lock and each one sees the previous result.
After an `F()` update the Python object still holds the old number. Call `refresh_from_db()` if you need the new one.

Rule of thumb: when a new value depends on the old one, let the database compute it. Reach for `select_for_update()` only when the logic is too big for one expression.
