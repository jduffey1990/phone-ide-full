Return a function that runs `x` through every function in `fns`, first to last.

- `pipe([add1, double])(3)` is `8`: add 1 first, then double
- `pipe([])(3)` is `3`

One line inside the function.
