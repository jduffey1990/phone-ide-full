A batch has two kinds of failure, and they deserve opposite treatment.

An error status for one id is about that id: the user was deleted, or the server hiccuped on that request.
The other ids are unaffected, so the batch records the status and carries on.

Anything else, a type error, a missing key, a dead network, is about the client.
It will happen for every id, and folding it into the report turns a crash you would fix in a minute into a report full of "failed" that looks like a data problem.

So the code that turns a failure into an entry in `failed` must recognize exactly "the server answered with an error status" and nothing wider.
A catch-all around each request, or a "collect every outcome" helper, handles both kinds the same way and loses the distinction.

The limit is the other half of being a good client: a thousand ids should not become a thousand simultaneous connections.
At the peak exactly `limit` requests are in flight, and a new one starts each time one finishes.

Rule of thumb: handle the narrowest failure that means "this item failed", and let everything else crash loudly.
