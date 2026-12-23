The snapshot is a copy of all posts at the moment this call started.
Restoring it on failure writes back every field as it was then, including post 2, which another call changed and the server accepted in the meantime.
That is a lost update, the same race a database has with read-modify-write.

The fix is to undo the operation instead of restoring the world: remember what this call did (`liked` is the value it set) and apply the inverse to the one post it touched.
Changes made by other calls in between are left alone.

There is still an edge: two toggles of the same post in flight at once.
Real apps usually disable the button while its request is pending, or queue requests per post.

In Vue this usually runs against a Pinia store or a `reactive` object, and the view updates on both the flip and the undo, because both are plain writes through the proxy.

Rule of thumb: roll back with the inverse of your own change, not with a snapshot.
