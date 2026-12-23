A customer may hold at most one active booking per tour.
Cancelled bookings (`cancelled_at` set) do not count, so booking again after cancelling must work.

Enforce it in the database by filling in `constraints`.
