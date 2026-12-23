The window has two moves: grow on the right until it covers `t`, then shrink on the left for as long as it still does.
Every shortest answer is a window that has just been shrunk as far as it can go, so recording the window at those moments finds it.

The cost is in the question "does the window cover `t` right now?".
Comparing two tables of counts at every step answers it, but that is a scan per character.

Keep one count per character instead: how many more of it the window needs.
It starts at the character's count in `t`, goes down by one when the character enters the window, and goes up by one when it leaves.
A count below zero means the window holds a surplus of that character.

Then keep a single number, the total still missing, which starts at the length of `t`.
It goes down only when an entering character had a need above zero, and it goes up only when a leaving character's need rises above zero.
The window covers `t` exactly when that number is 0, which is one comparison.

The need counts handle repeats in `t` without a special case.
With `t = "aa"`, the first `a` lowers the need from 2 to 1 and the second from 1 to 0, and a third would be surplus.

Shrinking is where the surplus matters.
In `"aaab"` with `t = "ab"`, the window first covers `t` as the whole string, and the two extra `a`s on the left fall away to leave `"ab"`.

Each index enters the window once and leaves once: O(len(s) + len(t)) time, with one count per distinct character.

Rule of thumb: when "is the window valid?" needs a scan, find one number that changes by at most one per step and answers it.
