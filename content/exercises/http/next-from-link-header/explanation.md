The `Link` header (RFC 8288) is a comma-separated list, but the separator is only meaningful outside the angle brackets: a URL inside `<...>` can contain commas, semicolons, even `rel=`.
Splitting on `,` cuts `labels=bug,ui` in half and the URL comes back as `https://x.test/i?labels=bug`.

Matching whole `<url>; rel="..."` pairs avoids the problem.
A pattern for "everything up to the closing bracket" cannot run past it, so a comma inside the URL is just another character.
`rel` can hold several space-separated values (`rel="next last"` is legal), so test whether `next` is one of them instead of comparing the whole string.

Servers also send `prev`, `first`, and `last`.
Use `next` to page, never `last` to compute page numbers: the server is free to change its page size or switch to cursors.

Rule of thumb: parse delimited formats by matching the tokens you want, not by splitting on a delimiter that can appear inside them.
