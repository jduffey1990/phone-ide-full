A RegExp object is stateful.
With the `g` (or `y`) flag, `test` and `exec` start searching at `regex.lastIndex`, and on a match they set `lastIndex` to the end of that match.
On a failed search they reset it to 0.

So the first `test("42")` matches and leaves `lastIndex` at 2.
The second call starts searching `"42"` at index 2, finds nothing, returns `false`, and resets to 0.
The third call is `true` again.
Because the regex lives at module level, the state leaks between unrelated callers.

`g` means "find all matches" and only makes sense with `matchAll`, `replace`, or an `exec` loop.
A yes-or-no question about the whole string never needs it.

Rule of thumb: no `g` on a regex used with `test`, especially one stored in a constant.
