A cache is a dict shared by every request, so the key decides which requests are treated as the same.
Too specific and equal requests miss each other (bug 1). Not specific enough and one user's response is served to another (bug 3, and the reason the user is in the key at all).

Sorting the parameters gives one spelling for one meaning.
`urlencode` percent-escapes `&` and `=` inside values, so the separators can only come from the structure, never from user input.
Hashing the result gives a fixed-length key of hex characters, which fits memcached's rule of at most 250 bytes with no spaces or control characters (Django warns with `CacheKeyWarning`).
Keep a readable prefix like the view name so you can still find or invalidate keys by eye.

Django's `cache_page` builds its key from an md5 of the full URL plus the headers named in `Vary`, without sorting the query string, so reordered parameters are separate entries there too: wasteful but safe.

Rule of thumb: build the key from every input, in a canonical encoding, then hash it.
