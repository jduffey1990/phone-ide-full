The `g` and `y` flags make a RegExp object stateful.
`test` and `exec` start searching at `regex.lastIndex`; a match sets `lastIndex` to where the match ended, and a failure resets it to `0`.

With one regex shared by every call, matching `"ABC123"` leaves `lastIndex` at 6.
The search in `"XYZ789"` then starts at position 6, past its end, and fails, which resets `lastIndex` to 0, so the code after that passes again.

`g` only makes sense when you want every match in one string: `str.match(re)`, `str.matchAll(re)`, and `str.replace(re, ...)` all reset `lastIndex` themselves.

Rule of thumb: no `g` on a regex used with `test`, above all one stored in a module-level constant.
