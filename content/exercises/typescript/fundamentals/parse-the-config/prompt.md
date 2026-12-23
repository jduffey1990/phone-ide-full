Turn untrusted JSON into a `Config`.

- `host`: a non-empty string
- `port`: a whole number
- `debug`: a boolean, optional, `false` when missing

Throw an `Error` whose message names the first bad field, like `port must be a whole number`.
When the input is not an object at all, the message says `object`.
The result holds exactly those three fields, nothing extra.
