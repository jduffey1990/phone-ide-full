For each tour that has bookings, report the average tip per booking.
A booking with no tip recorded means the guest tipped nothing, and it should pull the average down.

Columns: `title`, `avg_tip_cents`, ordered by `title`.

Tables:

- `tours(id, title, city, guide_id, price_cents)`
- `bookings(id, tour_id, guest, tour_date, seats, tip_cents)`
