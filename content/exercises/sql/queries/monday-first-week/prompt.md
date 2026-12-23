Count bookings by day of the week, numbered Monday `1` through Sunday `7`.
Only weekdays that have bookings appear.

In SQLite, `strftime('%w', tour_date)` gives the weekday as text.

Columns: `weekday`, `bookings`, ordered by `weekday`.

Tables:

- `bookings(id, tour_id, guest, tour_date, seats, tip_cents)`
