Tag each booking with its season.

`seasons.ends_on` is the first day after the season, so Spring ends on the day Summer starts.

Columns: `id` (the booking), `tour_date`, `season`, ordered by `id`.

Tables:

- `bookings(id, tour_id, guest, tour_date, seats, tip_cents)`
- `seasons(name, starts_on, ends_on)`
