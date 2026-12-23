The key turns each label into its rank: `("ERROR", "WARN", "INFO").index("WARN")` is 1.
The sort then compares small ints instead of strings.
Python's sort (Timsort) is stable: items with equal keys keep their input order, so entries within a level stay in log order for free.

`index` is a linear scan, fine for three labels.
For many labels, build a dict once: `rank = {lvl: i for i, lvl in enumerate(order)}` and use `key=lambda e: rank[e["level"]]`.

Rule of thumb: custom orders are a lookup from label to rank.
