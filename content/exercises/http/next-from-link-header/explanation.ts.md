`header.matchAll(pattern)` needs the `g` flag and yields one match per link, with the URL and the rel text in groups 1 and 2.
`[^>]*` is the "up to the closing bracket" piece.

`res.headers.get("Link")` returns `null` when the header is absent.
In a browser it also returns `null` for a cross-origin response unless the server lists the header in `Access-Control-Expose-Headers`.
