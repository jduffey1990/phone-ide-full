`UNION` is a set operation: it concatenates the two results, then removes duplicate rows, usually by sorting or hashing everything.
The rows here are a single number, so the second 1500 and the cash 2000 look like duplicates and vanish.
The total drops from 7700 to 4200 with no warning.

`UNION ALL` only concatenates, so every payment survives.
It is also cheaper, since there is no deduplication step.

Keeping the `id` and a source label in the rows would make them distinct and hide the bug, but that is luck, not correctness.

Rule of thumb: default to `UNION ALL`; write `UNION` only when you mean "remove duplicates", and know which columns make a row a duplicate.
