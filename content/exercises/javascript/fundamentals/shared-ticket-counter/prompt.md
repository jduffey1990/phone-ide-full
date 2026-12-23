Every `Ticket` gets the next id in sequence, starting at `1`, no matter which code creates it.

`new Ticket().id` is `1`, the next `new Ticket().id` is `2`, and so on.
`Ticket.reset()` starts the sequence over at `1`.

The counter is not stored on the tickets: `Object.keys(ticket)` is `["id"]`.
