`Counter(word)` maps each letter to how many times it appears.
Since Python 3.10, `a <= b` on Counters checks that `a[k] <= b[k]` for every key, with missing keys counting as 0.

`set(word) <= set(tiles)` looks right but throws the counts away, so one `t` tile seems to cover both `t`s in `letter`.

Rule of thumb: when quantities matter, compare Counters, not sets.
