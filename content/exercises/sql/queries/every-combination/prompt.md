For each Denver tour and each day from June 1 to June 3, show how many seats were booked.
Combinations with no bookings show `0`.

Columns: `title`, `day`, `seats`, ordered by `title`, then `day`.

| title | day | seats |
| --- | --- | --- |
| Brewery Walk | 2026-06-01 | 0 |
| Brewery Walk | 2026-06-02 | 4 |
| ... | ... | ... |

Tables:

- `tours(id, title, city, guide_id, price_cents)`
- `bookings(id, tour_id, guest, tour_date, seats, tip_cents)`
