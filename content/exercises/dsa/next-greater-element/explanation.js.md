`Map.get` returns `undefined` for a value that never found a greater one, so `map.get(x) ?? -1` supplies the default.
Do not use `||` for it: a next greater value of `0` is a real answer and `||` would turn it into `-1`.
