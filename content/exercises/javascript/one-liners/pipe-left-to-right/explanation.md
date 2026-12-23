`reduce(fn, x)` starts the accumulator at `x` and replaces it with each function's result in turn, so the value flows through the list front to back.
With no functions the accumulator is never replaced, so the input comes straight back: the identity, for free.

`reduceRight` walks back to front, which is `compose`: `compose(f, g)(x)` is `f(g(x))`, matching how the nested call reads.

Rule of thumb: `pipe` reads in the order things happen, which is why most code that chains transforms prefers it.
