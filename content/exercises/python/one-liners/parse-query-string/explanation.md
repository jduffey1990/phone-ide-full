`p.partition("=")` scans for the first `=` and returns a 3-tuple `(before, "=", after)`.
When there is no `=`, it still returns three parts: `(p, "", "")`.
So `k, _, v` always unpacks, where `p.split("=")` would give one piece for `flag` and three for `token=x=y`, and the unpack would raise.

The inner generator feeds the dict comprehension one tuple at a time, and `if k` drops the empty pieces that `split("&")` produces for `&&`, a trailing `&`, or `""`.

Real URLs also need percent-decoding, which `urllib.parse.parse_qsl` handles.

Rule of thumb: when a separator may be missing or repeated, `partition` beats `split` plus indexing.
