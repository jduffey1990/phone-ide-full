Talking points:
- "Money in floats is a trap: 1.15 isn't exactly representable, so 1.15*100 is
  114.9999..., and int() truncates that to 114. round() goes to nearest, which
  is what cents need."
- "Bigger picture in a real system you'd store cents as ints from the start
  (or use Decimal) and never let dollars-as-float near arithmetic."
