Let `best(i)` be the most you can take from the first `i` houses.
For house `i` there are two choices: skip it, keeping `best(i - 1)`, or take it, which forbids house `i - 1` and gives `value + best(i - 2)`.
`best(i)` is the larger of the two.

Two tempting shortcuts fail.
Alternating (all even houses or all odd ones) misses answers that skip two in a row, like `[2, 1, 1, 2]`.
Grabbing the largest house first misses `[5, 6, 5]`, where two smaller houses beat the big one.
The recurrence considers both options at every house, which is what makes it correct.

Only `best(i - 1)` and `best(i - 2)` are read, so two variables carry the whole table.

O(n) time, O(1) space.

Rule of thumb: when each item has a "take or skip" choice that constrains its neighbors, write `best(i)` in terms of a few earlier `best`s.
