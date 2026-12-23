Talking points:
- "min(..., key=lambda t: t['price']) returns the whole winning dict; I pull
  its name out."
- "default=None is the clean empty-guard - plain min([]) raises ValueError.
  Ties go to the first element, which is min's documented behavior."
