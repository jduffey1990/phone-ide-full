Talking points:
- "Default arguments are evaluated ONCE when the function is defined, not per
  call. A mutable default like []=[] is shared across calls, so state leaks."
- "The fix is the None sentinel: default to None and build a fresh list inside
  the body, so every defaulted call starts empty."
