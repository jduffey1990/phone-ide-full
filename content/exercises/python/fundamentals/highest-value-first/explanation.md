sorted() calls the key function once per item and compares the results, never the items themselves.
Here each item is a (key, value) tuple and the key picks index 1.
Sorting is stable, so tied values keep their original order, even with reverse=True.
