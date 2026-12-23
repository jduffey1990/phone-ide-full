`(?<=X)` is a zero-width assertion.
At the current position, the engine checks that the text just before it matches `X`, and consumes nothing.
So the match starts after the `$`, and `match` with the `g` flag returns just the digits.

Without lookbehind you would capture the number in a group and read `m[1]` from `matchAll`, or match `"$12.50"` and slice the `$` off.

The family: `(?<=X)` preceded by, `(?<!X)` not preceded by, `(?=X)` followed by, `(?!X)` not followed by.
Lookbehind reached Safari last, in 16.4; on older iOS the regex literal is a SyntaxError when the script loads.

`match` with `g` returns `null`, not `[]`, when nothing matches, hence the `?? []`.

Rule of thumb: lookarounds when the context decides the match but should not be part of it.
