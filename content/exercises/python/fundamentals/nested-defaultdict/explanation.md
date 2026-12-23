Talking points:
- "The factory is a lambda that returns ANOTHER defaultdict(int). So the
  outer dict auto-creates an inner counter dict per new day, and the inner
  one defaults new tours to 0 - `totals[day][tour] += pax` just works."
- "Why a lambda and not `defaultdict(defaultdict(int))`? The factory has to
  be a CALLABLE that makes a fresh inner dict each time. Passing
  `defaultdict(int)` would share ONE inner dict across all days. The lambda
  defers construction so each day gets its own."
- "One pass, O(n)."
