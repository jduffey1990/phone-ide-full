The Map holds a promise per key only while a request is in flight.
A second caller for the same key finds it there and gets the same promise object, so both await one network call.

`.finally` runs its callback when the fetch settles either way, removes the key, and passes the original result or error through unchanged.
The promise it returns is what gets stored and returned, so a caller awaiting it resumes only after the delete has already happened; an immediate follow-up call sees an empty slot and fetches fresh.

Leaving entries in the Map would turn this into a cache with no expiry, and remembering a failure would make a single bad response permanent.

Rule of thumb: dedupe and cache are different promises to your callers.
Dedupe is always safe; a cache needs an invalidation story.
