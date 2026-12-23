`reduce` walks the array once, carrying an accumulator.
Here the accumulator is the value being transformed, the seed is the input, and each element is a function, so step `i` computes `fns[i](resultSoFar)`.
After the last step the accumulator is `fn_n(...fn_2(fn_1(input)))`.

With an empty array the callback never runs and reduce returns the seed, which is exactly the identity function you want.
The returned arrow captures `fns` in a closure but keeps no other state, so calling the pipeline twice gives the same answer.

Rule of thumb: when you find yourself nesting calls `c(b(a(x)))`, a reduce over `[a, b, c]` with `x` as the seed reads in the order things happen.
`reduceRight` gives you the mathematical `compose` order instead.
