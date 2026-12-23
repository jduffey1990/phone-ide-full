`contains(list, value)` is `true` when `value` is somewhere in `list`.

- `contains([1, NaN], NaN)` is `true`
- `contains([0], -0)` is `true`
- `contains([1, 2], 3)` is `false`
