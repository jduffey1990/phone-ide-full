`pipe(...fns)` returns one function that passes its input through every function, first to last.

- `pipe(f, g)(x)` is `g(f(x))`
- `pipe()(x)` is `x`
