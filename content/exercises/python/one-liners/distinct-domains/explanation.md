`rsplit("@", 1)` scans from the right and stops after one cut, so it returns at most two pieces: everything before the last `@`, and the domain.
`split("@")[1]` cuts at every `@` and takes the second piece, which is `b"` for a quoted local part.

The braces make a set comprehension, so duplicates collapse as they are added.

Rule of thumb: the field you want is at the end, so split from the end, once.
