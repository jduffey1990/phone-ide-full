Talking points:
- "seq[start:stop:step]. Negative step reverses; step 2 takes every other;
  a negative start counts from the end."
- "Every slice returns a NEW list, so none of this touches the input - and
  slicing never IndexErrors, it just returns whatever's in range."
