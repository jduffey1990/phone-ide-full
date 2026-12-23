An `async function*` combines both kinds of pausing.
`await` pauses it while a page loads; `yield` pauses it until the consumer's `for await` asks for the next item.
Nothing runs ahead: after yielding item 2, the generator is frozen mid-`yield*` until the loop comes back, and if the loop `break`s, the generator is closed and the next fetch never happens.

`yield*` over the page's array hands out its items one at a time, and an empty page simply yields nothing and moves on.
The `do...while` shape fetches the first page unconditionally (its cursor is `null`, which is also the stop value) and checks for the end after each page.
A plain `while (cursor !== null)` would never start.

Collecting everything into an array first would work for small data, but it fetches every page even when the caller only wanted the first match, and holds everything in memory.

Rule of thumb: expose paginated APIs as async iterables, and let the consumer's loop decide how much to fetch.
