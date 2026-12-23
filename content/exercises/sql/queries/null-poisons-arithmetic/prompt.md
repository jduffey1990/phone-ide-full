For each booking, work out what the guest paid: seats times the tour price, plus the tip.
A booking with no tip recorded means the guest did not tip.

Columns: `id` (the booking), `paid_cents`, ordered by `id`.

| id | paid_cents |
| --- | --- |
| 1 | 10000 |
| 2 | 4500 |
| ... | ... |

Tables:

- `tours(id, title, city, guide_id, price_cents)`
- `bookings(id, tour_id, guest, tour_date, seats, tip_cents)`
