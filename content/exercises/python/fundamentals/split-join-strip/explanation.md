Talking points:
- "split(',') cuts on each comma and keeps empty fields between adjacent
  commas; then I strip() each field to drop the sloppy whitespace."
- "Contrast with no-arg split(), which splits on ANY run of whitespace and
  drops empties - different tool for different input."
