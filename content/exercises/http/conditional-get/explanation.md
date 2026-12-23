An ETag is the server's opaque label for one version of a resource.
Sending it back in `If-None-Match` asks "send the body only if it no longer matches this".
If nothing changed, the server answers `304 Not Modified` with an empty body, a few hundred bytes of headers, and often skips rendering the resource at all.
The client then uses its stored copy.

Unlike a time-based cache, this is never stale: every call still makes a round trip, but an unchanged resource costs almost nothing.
Many APIs do not count 304 answers against a rate limit, which makes conditional requests the standard way to poll.

A 304 is neither a success with a body nor an error.
It has to be recognized before the general "was this OK" check, or "nothing changed, use your copy" gets reported as a failure, and there is nothing in it to parse.

The cache stores the ETag and the body together, because a 304 is meaningless without the body it confirms.
A response without an ETag cannot be revalidated, so it is returned and not stored.
A fresh 200 overwrites the entry, so the next request revalidates against the newest version.

Rule of thumb: store the ETag with the body, send `If-None-Match`, handle 304 first, and treat ETags as opaque strings, quotes included.
Combine with a time-based cache when you want to skip even the round trip for a while.
