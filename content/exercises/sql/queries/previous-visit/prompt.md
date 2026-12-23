For every booking, show the date of the same guest's previous booking.
A guest's first booking shows `NULL`.
Bookings on the same day are ordered by `id`.

Columns: `id`, `guest`, `tour_date`, `previous_date`, ordered by `id`.

Tables:

- `bookings(id, tour_id, guest, tour_date, seats, tip_cents)`
