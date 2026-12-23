`sort` calls your comparator on pairs and only looks at the sign of the result.
The rank table turns each label into a number, so `rank(a) - rank(b)` is negative when `a` should come first.

Two details decide whether it works.
`RANK["someday"]` is `undefined`, and `undefined - 2` is `NaN`, which `sort` treats as "equal", so unknown tickets end up wherever they started.
Defaulting with `?? 3` fixes that, but `|| 3` would also turn `high`'s rank `0` into `3` and send the most urgent tickets to the bottom.

`sort` has been required to be stable since ES2019, so equal ranks keep their relative order.
It also sorts in place, which is why the copy comes first (or use `toSorted`).

Rule of thumb: when a lookup can legitimately return `0`, default it with `??`.
