`Array.shift()` is O(n), so a queue built on it gets slow on a big grid.
Keeping the current round as one array and building the next round as another avoids shifting, and the minute boundary comes for free.
