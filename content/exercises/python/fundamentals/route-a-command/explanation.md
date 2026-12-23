`match` evaluates the subject once and tries each `case` from the top.
A list pattern like `["go", direction]` matches only a sequence of exactly two items whose first equals `"go"`, and binds the second to `direction`.
`["take", first, *rest]` requires at least two items and collects the extras into a list, so a bare `take` falls through.
`"quit" | "exit"` is an or-pattern of literals, and `_` matches anything without binding.

Bare names in a pattern are capture targets, not comparisons: `case QUIT:` would match everything.
Compare against constants with dotted names, like `Command.QUIT`, or with literals.

Rule of thumb: when the branches depend on the shape of the data, match on the shape.
