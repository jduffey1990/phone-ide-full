`urlsplit` parses the text into a named tuple of the five parts, and `urlunsplit` joins them again.
`parse_qsl` decodes the query into `(key, value)` pairs, `dict` lets new values replace old ones while keeping the original key order, and `urlencode` re-encodes the result.

`parse_qsl` drops pairs with empty values by default, so `debug=` vanishes without `keep_blank_values=True`.
