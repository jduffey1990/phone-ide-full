`bookings` is a list of `(guest, room)` pairs in booking order, and a later booking of the same room replaces an earlier one.
Build `{room: guest}` for the current occupants, ignoring every booking made by a guest in `cancelled`.

`([('ann', 101), ('bob', 101)], {'bob'})` gives `{101: 'ann'}`.

One line.
