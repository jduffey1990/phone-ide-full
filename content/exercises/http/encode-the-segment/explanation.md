A URL path is split on `/` into segments before any routing happens, and `?` and `#` end the path entirely.
Interpolating raw input means the input decides the structure: `../posts` turns `/users/../posts` into `/posts` after normalization, which is path traversal.

Percent-encoding the value as a single segment turns every structural character into data: `/` becomes `%2F`, `?` becomes `%3F`, `#` becomes `%23`.
The server splits the path first and decodes each segment after, so the value arrives whole.

Query-string encoding is the wrong tool here.
`+` means a space only in a query string (form encoding); in a path, `+` is a literal plus, so a space has to be `%20`.

Rule of thumb: encode each dynamic path piece as one segment, slash included, and build query strings with a query string builder.
