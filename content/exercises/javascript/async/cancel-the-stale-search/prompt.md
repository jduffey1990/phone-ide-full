`latestOnly(search)` wraps a search function for a type-ahead box.

Each call starts a new search, and the search before it, if it is still running, is cancelled: only the latest query matters.

`search(query, signal)` takes an `AbortSignal` and stops when the signal aborts.
The wrapped function returns whatever `search` returns.
