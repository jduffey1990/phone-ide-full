`dedupe(fetchFn)` returns a function that fetches by key, where calls for the same key that overlap share a single `fetchFn` call.

Once that call has settled, success or failure, the next call for the key fetches again: this shares work, it does not cache results.

Different keys never share.
