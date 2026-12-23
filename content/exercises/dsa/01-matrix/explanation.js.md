`Array.shift()` is O(n), so a queue built on it is quadratic on a big grid.
Push onto one array and walk it with an index instead: cells already processed stay in the array, and nothing is ever shifted.
