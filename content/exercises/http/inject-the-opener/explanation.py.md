What `urlopen` returns is a context manager.
Used in a `with` block, it is closed when the block ends, even if `read()` raises halfway through.

The body arrives as bytes, not text.
`json.loads` accepts bytes directly and detects the encoding, but decoding explicitly says what is happening at the point where bytes become text.
