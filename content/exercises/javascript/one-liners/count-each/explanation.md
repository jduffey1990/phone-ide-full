Object keys are always strings or symbols.
`counts[1]` runs `ToPropertyKey(1)` first, which is the string `"1"`, so the number and the string land in one slot.

A Map compares keys with SameValueZero and stores them as given: numbers, strings, objects, `NaN`, each its own key.

`Map.prototype.set` returns the map itself, which is what lets the reduce stay one expression: the callback's return value is the next accumulator.
`counts.get(x) ?? 0` starts a missing count at zero.

Rule of thumb: count and index into a Map whenever the keys come from data rather than from your code.
