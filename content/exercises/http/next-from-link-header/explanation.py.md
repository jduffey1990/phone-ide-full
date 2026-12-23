`re.findall` with two groups returns a list of `(url, rels)` tuples, one per link, which is the whole parse.
`[^>]*` is the "up to the closing bracket" piece.

`fetch_json` does not expose response headers, so Run parses a sample header and fetches the page it points to.
