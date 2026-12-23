Talking points:
- "zip pairs the two parallel lists so I never index with `names[i]` - that
  also means it naturally stops at the shorter list if they mismatch."
- "enumerate(..., start=1) hands me the 1-based rank, so there's no manual
  counter to initialize or forget to increment."
- "It collapses to a single list comprehension with an f-string."
