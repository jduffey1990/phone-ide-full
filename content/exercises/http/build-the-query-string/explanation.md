A query string is `key=value` pairs joined by `&`, so `&`, `=`, `#`, `+` and spaces inside a value change its meaning.
Gluing raw input in turns `q=salt & pepper` into a `q` of `"salt "` and a stray key `" pepper"`, and a `#` ends the URL entirely, becoming a fragment the server never sees.

A query string builder takes the raw pairs and percent-encodes each key and value as it joins them: `&` becomes `%26`, `=` becomes `%3D`, and a space becomes `+`.
The server decodes each piece after splitting on `&` and `=`, so the value arrives exactly as it left.

Optional parameters are filtered before encoding, and the filter has to test for "not set" and nothing else.
A truthiness test also drops `0` and `""`, and page 0 or an empty search are real requests.

Rule of thumb: never build a query string by joining text; hand the pairs to the builder, and filter on null, not on falsiness.
