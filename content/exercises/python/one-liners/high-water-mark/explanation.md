`accumulate(it, func)` yields the first item, then repeatedly `total = func(total, next_item)` and yields `total`.
The default `func` is addition, which gives running sums.
Passing the builtin `max` makes `total` the largest value seen so far.

Starting from the first item, not from 0, is what makes the negative case right.

Rule of thumb: any "so far" sequence is `accumulate` with the right two-argument function.
