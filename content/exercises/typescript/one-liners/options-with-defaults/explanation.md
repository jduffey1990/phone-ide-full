Two defaults are at work in `({ host = "localhost", port = 5432 }: Options = {})`.
The outer `= {}` runs when the whole argument is `undefined`, so `address()` destructures an empty object instead of throwing `Cannot read properties of undefined`.
Each inner default runs when that property reads as `undefined`, whether it was missing or explicitly set to `undefined`.

Neither default looks at truthiness, so `port: 0` stays `0`.
The flip side: `null` is not `undefined`, so `{ port: null }` would come through as `null`, and that is usually what an API boundary should reject rather than paper over.

Rule of thumb: put defaults in the parameter pattern, and add `= {}` whenever the whole options object is optional.
