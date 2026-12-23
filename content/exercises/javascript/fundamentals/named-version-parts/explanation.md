`(?<name>...)` is a capturing group that is also registered under a name.
When the regex matches, the result array still holds the captures by position (`m[1]`, `m[2]`, ...), and `m.groups` is an object mapping each name to its captured text.
A group that did not take part in the match is `undefined` there.

Captures are always strings, so numbers need converting.
Names survive edits: add a group in front and `m[1]` silently changes meaning, while `groups.major` does not.
They also work in replacement strings, as `$<major>`.

Rule of thumb: name the groups whenever you read more than one capture.
Anchor with `^`, and with `$` too when the whole string must match.
