`Array.shift()` is O(n), so a queue built on it turns a wide level quadratic.
Holding the whole level as an array and building the next one from it avoids shifting at all, and the level boundary comes for free.
