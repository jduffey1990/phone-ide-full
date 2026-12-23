`groupby` walks the iterable once and starts a new group every time the key changes from the previous item.
It never looks back, so unsorted input `tue, mon, tue` yields three groups, and the dict comprehension's second write under `'tue'` replaces the first.

Sorting by the day first makes equal days adjacent.
Sorting by the day only, not the whole tuple, keeps the stable sort from reordering names within a day.

Each group is a lazy view into the shared iterator and is gone once `groupby` moves on, which is why the inner list is built right there.

Rule of thumb: `groupby` means "sort by the same key first", unless you want runs.
