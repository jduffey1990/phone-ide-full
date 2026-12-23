The report runs on 2026-06-07.
List the bookings for tours in the last seven days, counting the report day itself as one of the seven.

In SQLite, `date('2026-06-07', '-3 days')` gives `2026-06-04`.

Columns: `id`, `tour_date`, ordered by `id`.

Tables:

- `bookings(id, tour_id, guest, tour_date, seats, tip_cents)`
