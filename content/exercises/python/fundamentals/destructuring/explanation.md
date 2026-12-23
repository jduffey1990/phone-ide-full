Talking points:
- "`name, *scores = row` splits the head from the tail in one line; `scores`
  is always a list, even when it's empty - so the no-scores case needs no
  special branch beyond the divide-by-zero guard."
- "`{**defaults, ...}` builds a NEW dict and lets my computed keys override
  the defaults - `passed` here wins over `defaults['passed']` because later
  keys win. Using defaults.update(...) instead would mutate the caller's dict."
