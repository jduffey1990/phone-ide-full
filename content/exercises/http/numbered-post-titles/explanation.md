A query string such as `?userId=5` is an instruction to the server: filter before you answer.
Only the matching rows are serialized, sent, and decoded.
Fetching every post and filtering on the client returns the same lines, but it downloads the whole collection each time, and that cost grows with everyone else's data instead of with this user's.

The number in each line is the position in the response, counted from 1.
It is not the post's `id`, which is global across all users.

Rule of thumb: when the API can filter, say so in the URL, and keep client code for what the server cannot do.
