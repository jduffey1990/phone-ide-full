Ten requests for the same post run at the same time and the view counter goes up by 1, not 10.

Fix `record_view`, which counts one view of the post.

`db` has three methods, each one round trip:

- `get(pk, field)` returns the value.
- `set(pk, field, value)` stores a value.
- `add(pk, field, delta)` runs `UPDATE ... SET field = field + delta`.

Other requests run while you wait on a round trip.
