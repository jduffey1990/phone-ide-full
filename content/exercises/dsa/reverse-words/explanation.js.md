`s.split(" ")` cuts at every single space, so `"a  b".split(" ")` is `["a", "", "b"]`.
An empty string is falsy, so `.filter(Boolean)` removes those pieces.
Splitting on the pattern `/ +/` handles runs in the middle but still leaves an empty string at each end when `s` starts or ends with a space, and `"".split(" ")` is `[""]`, not `[]`.
