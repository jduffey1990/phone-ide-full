`Map.get` returns `undefined` for a character that is not in `t`, so default it with `?? 0` before doing arithmetic.
Compare the need with `> 0` instead of testing it for truthiness: a negative need is truthy, and it means surplus.
Slice the answer out once at the end from a saved start and length, because building a substring at every candidate copies the window each time.
