`dict.fromkeys(ids)` dedupes and keeps first-seen order, so `zip(user_ids, users)` after `asyncio.gather` pairs each id with its own answer.
A `set` dedupes too, and works here as long as the same iteration feeds both the requests and the `zip`.
`{**post, "author": name}` builds a new dict, which is what leaves the input untouched.
