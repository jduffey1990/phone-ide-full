`save_all` is supposed to save every pair, one after another, but `store` stays empty and Python prints a warning.
`save` is a pretend write: it gives the loop a turn, then stores the value.

Fix it.

`await save_all(store, [("a", 1), ("b", 2)])` leaves `store == {"a": 1, "b": 2}`.
