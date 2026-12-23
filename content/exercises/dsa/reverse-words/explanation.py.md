`s.split()` with no argument and `s.split(" ")` are different operations.
With no argument it splits on runs of whitespace and drops the empty strings at both ends, which is exactly what this problem needs.
With `" "` it splits at every single space, so `"a  b".split(" ")` is `["a", "", "b"]`.
