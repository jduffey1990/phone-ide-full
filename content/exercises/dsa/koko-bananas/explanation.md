Nothing here is a sorted list, but there is a sorted question.
Ask of any speed: "can she finish in time at this speed?"
Slow speeds say no, fast speeds say yes, and once the answer is yes it stays yes for every faster speed.
The answers run no, no, no, yes, yes, yes, and the problem wants the first yes.
That is the same boundary search as finding a first bad version, run over the range of possible answers instead of over indices.

The check for one speed is direct.
A pile of `p` bananas takes `p / k` hours rounded up, because a partial hour still uses the whole hour.
Add that up over the piles and compare with `h`.

The range of speeds worth trying is 1 up to the biggest pile.
At the biggest pile's size every pile takes one hour, and going faster gains nothing, since she never starts a second pile in the same hour.

Then search: if the midpoint speed works, it might be the smallest that does, so keep it (`hi = mid`).
If it does not, every slower speed fails too (`lo = mid + 1`).
When the range closes, `lo` is the answer.

Each check costs one pass over the piles, and there are about log2(biggest pile) checks: 30 for a billion, where trying every speed would take a billion passes.
Rule of thumb: for "the smallest value that works", if working at one value means working at every larger one, binary search the values and write only the yes-or-no check.
