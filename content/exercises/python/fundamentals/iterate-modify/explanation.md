Talking points:
- "Never mutate the collection you're iterating - removing an element shifts
  the rest left and the loop skips the next one. I build a new list instead."
- "A comprehension is the idiomatic 'filter into a new list', and it leaves the
  caller's list untouched."
