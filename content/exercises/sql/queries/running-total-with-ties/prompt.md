Walk the bookings in date order, breaking ties by `id`, and show the running total of seats sold up to and including each booking.

Two bookings on the same day must still get different running totals.

Columns: `id`, `tour_date`, `seats`, `seats_so_far`, ordered by `tour_date`, then `id`.

| id | tour_date | seats | seats_so_far |
| --- | --- | --- | --- |
| 1 | 2026-06-01 | 2 | 2 |
| 2 | 2026-06-01 | 1 | 3 |
| ... | ... | ... | ... |

Tables:

- `bookings(id, tour_id, guest, tour_date, seats, tip_cents)`
