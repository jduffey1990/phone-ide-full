Talking points:
- "dict.get(key, 0) returns 0 for a missing key WITHOUT inserting it, so I can
  accumulate into a plain dict - same result as defaultdict, no import."
- "One pass, O(n). I'd reach for defaultdict(int) or Counter in real code, but
  knowing the .get() form proves I understand what they're sugar for."
