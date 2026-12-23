A retry is only useful if the next attempt can get a different answer, and the status code says whether it can.

A 4xx means the request itself is wrong: bad input (400), no permission (403), no such thing (404), a conflict (409).
Sending the same bytes again gets the same answer, so a retry only adds latency and load, and delays the real error.

A 5xx means the server failed to handle a request that may well be fine: a crashed process, a deploy, a timeout to its database.
429 is the one 4xx that is about timing instead of content: you sent too many, wait and it will work.
Both describe the server's state right now, and that state changes.

The loop shape keeps the count honest: one initial try, then at most one retry per delay, and each delay comes before its retry, never after the last attempt.
Returning the last response instead of raising keeps this function about transport, and leaves "what does a 500 mean here" to the caller.

Rule of thumb: retry 429, 5xx and connection errors, never other 4xx, and cap the attempts.
Retrying a request that creates something is only safe with an idempotency key.
