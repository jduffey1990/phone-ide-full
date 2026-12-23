A dict comprehension runs its loop and, for each item that passes the `if`, executes `d[room] = guest`.
Writing to an existing key replaces the value, so later bookings win.

If you build the full inversion first and then delete cancelled guests, bob's booking has already replaced ann's under 101, and deleting it leaves the room empty.
With the `if` inside the comprehension, bob's pair never reaches the assignment, so ann is still there.

Rule of thumb: when later writes win, filter before writing, not after.
