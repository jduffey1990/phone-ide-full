Talking points:
- "divmod gives quotient and remainder together, so each unit conversion is
  one call instead of a // and a % pair."
- "`:02d` zero-pads to two digits in the f-string; hours are left bare so they
  can grow past 99 without truncation."
