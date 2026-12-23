`collections.Counter(s)` is the whole first pass.
Calling `s.count(ch)` inside the loop instead rescans the string for every character, which is quadratic.
