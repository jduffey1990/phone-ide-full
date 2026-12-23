`first_error(lines)` returns the first line containing `'ERROR'`, or `None`.
`lines` may be a live log stream that never ends, so read no further than the match.

The current version gives the right answer for a list but never returns on a stream.
