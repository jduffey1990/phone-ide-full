Return a deep copy of the editor state for the undo history.

Changing anything in the copy, at any depth, must not affect the original.
`savedAt` must still be a `Date` and `tags` still a `Set`.
