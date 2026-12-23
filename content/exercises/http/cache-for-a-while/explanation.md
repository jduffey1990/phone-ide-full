Each entry is a pair: when it was stored, and what was stored.
Freshness is a comparison, "now minus stored time is less than the lifetime", made at read time, so nothing has to run in the background to expire entries.

Three details decide whether the cache is correct.

Presence is "there is an entry for this URL", never the truthiness of the cached value.
An empty list and `null` are real answers, and a cache that treats them as a miss never caches the most common answer to an empty search.

Strictly "less than" makes the boundary explicit: at exactly the lifetime the entry is stale.
Tests at the boundary are where caches disagree with their spec.

The store happens only after the fetch has succeeded.
A failure skips it, so an outage is not frozen into the cache for a minute.

The clock is a parameter so a test can move time by assignment instead of waiting.
In production pass a monotonic clock, which never jumps backwards when the system clock is adjusted.

Rule of thumb: store the timestamp with the value, compare at read time, inject the clock.
