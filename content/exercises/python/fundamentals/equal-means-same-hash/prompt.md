Email addresses compare equal ignoring case, and that works.
But putting an `Email` in a set raises `TypeError: unhashable type`.

Make `Email` work in sets and as a dict key, so that `{Email('Ann@x.io'), Email('ann@X.IO')}` has one member.
