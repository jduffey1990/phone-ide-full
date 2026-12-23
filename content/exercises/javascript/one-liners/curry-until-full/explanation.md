`fn.length` is the number of parameters `fn` declares before any default or rest parameter: 3 for `(a, b, c) => ...`.

Each call to `curried` gets the arguments collected so far.
If there are enough, it calls `fn`; if not, it returns a new arrow that closes over those arguments and, when called, calls `curried` again with the old ones plus the new ones.
Every partial application gets its own copy of `args`, which is why `add1` can be reused: nothing is shared or mutated between branches.
A version that pushes onto one shared array breaks on the second use.

Rule of thumb: curry when you want to preconfigure a function and pass it around (a logger with a fixed prefix, a validator with fixed rules).
It does not work with functions whose `length` is 0, like `(...args) => ...`.
