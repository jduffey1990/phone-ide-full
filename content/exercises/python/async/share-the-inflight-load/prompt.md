When a popular key expires, a hundred requests ask for it at the same moment and each one hits the database.

Change `Loader.get` so concurrent callers asking for the same key share one call to `load(key)` and all get its result (or its error).
This is not a cache: once a load has finished, the next `get` loads again.
Different keys load independently.
