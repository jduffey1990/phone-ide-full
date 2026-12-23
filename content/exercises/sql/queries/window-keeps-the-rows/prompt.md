Show every booking with its seat count and, on the same row, the average seats per booking for that booking's tour.

Columns: `id`, `seats`, `tour_avg_seats`, ordered by `id`.

| id | seats | tour_avg_seats |
| --- | --- | --- |
| 1 | 2 | 1.5 |
| 2 | 1 | 1.5 |
| ... | ... | ... |

Tables:

- `bookings(id, tour_id, guest, tour_date, seats, tip_cents)`
