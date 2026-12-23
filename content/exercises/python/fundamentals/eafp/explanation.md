Talking points:
- "EAFP - try the whole walk and catch the failure - instead of LBYL checking
  `if k in cur` at every level. It's cleaner and avoids a redundant lookup per
  step."
- "I catch KeyError (missing key) AND TypeError (subscripting a non-dict like an
  int partway down). An empty path returns data unchanged because the loop never
  runs."
