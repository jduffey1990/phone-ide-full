Talking points:
- "Counter(names) counts in one pass. I deliberately DON'T use most_common()
  for the final ordering because it breaks count ties by insertion order,
  which is non-deterministic-looking."
- "Instead I sort items with the tuple key (-count, name): count descending
  via negation, name ascending for a stable, alphabetical tiebreak. Then
  slice the top n - slicing past the end is safe, so big n needs no guard."
