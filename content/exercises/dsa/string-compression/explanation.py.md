`itertools.groupby(s)` yields one `(character, group)` pair per run, last run included, so it removes the flush problem entirely: the length of a run is `sum(1 for _ in group)`.
It is worth knowing, and worth being able to write the loop without it.
