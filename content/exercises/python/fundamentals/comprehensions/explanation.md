Talking points:
- "One dict comprehension does the filter (`if u['active']`) and the
  transform (`.lower()`) together - no accumulator dict, no manual loop."
- "Inactive users never produce a key, so they're dropped for free. Duplicate
  active names follow normal dict semantics: last write wins."
