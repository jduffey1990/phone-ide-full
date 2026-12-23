A tagged template calls the tag as `tag(strings, ...values)`.
`strings` is the array of literal pieces and is always one longer than `values`: `` html`${a}x${b}` `` passes `["", "x", ""]` and `[a, b]`.
The engine never joins them; the tag decides how.

That is why escaping inside a tag is safe and escaping a finished string is not: once the string is built, you cannot tell markup you wrote from markup a user typed.

The `strings` array is frozen and reused on every call from the same spot in the source, which libraries use as a cache key.

Rule of thumb: this is how lit-html, styled-components, GraphQL's `gql`, and SQL tags like postgres.js's work.
A SQL tag turns each value into a bind parameter instead of escaping it, which is safer still.
