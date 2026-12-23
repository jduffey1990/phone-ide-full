`(?<name>...)` is a capturing group with a label.
When `replace` builds each replacement, it expands `$<name>` to the text that group captured, just as `$1` expands to the first group.
The labels mean the replacement string `$<m>/$<d>/$<y>` reads as the output format, and reordering groups in the pattern cannot silently scramble it.

The `g` flag is what makes `replace` keep going: without it the engine stops after the first match.
`replaceAll` with a regex requires `g` and throws without it, which is a useful guard.

Rule of thumb: once a pattern has more than one group, name them.
