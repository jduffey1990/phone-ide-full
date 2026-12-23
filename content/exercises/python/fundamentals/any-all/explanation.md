Talking points:
- "all() and any() short-circuit over a generator - they stop at the first
  counterexample, no full scan needed."
- "The empty-input subtlety: all([]) is True but any([]) is False. Requiring a
  positive (any) makes empty input correctly return False."
