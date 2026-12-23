The N+1 pattern is one request for the list, then one more per row for related data.
With 100 posts that is 100 user requests, most of them asking for a user that was already asked for.

The fix has the same three steps in SQL, in an ORM, and over HTTP.
Collect the distinct keys, so each author is requested once.
Send those requests together, so the waits overlap and the cost is about one round trip.
Build a map from id to name and join in memory, one constant-time lookup per post, which also puts the answers back in post order whatever order the users arrived in.

If the API has a batch endpoint (`/users?id=1&id=2`), one request replaces the whole set, and on a database the same shape is one `WHERE id IN (...)` query.
Data-loader libraries automate exactly this: they gather the keys asked for in one tick and fetch the set.

Rule of thumb: never fetch inside a loop over rows; collect the keys, fetch the set, join in memory.
