The funnel is `view`, then `cart`, then `purchase`.

Using each user's first event of each kind, count:

- `viewed`: users who viewed
- `carted`: users who viewed, then carted at or after their first view
- `purchased`: users who carted as above, then purchased at or after their first cart

`events.at` holds a date and a time, like `2026-06-01 09:00`.

Return one row with those three columns.

Tables:

- `events(id, user_id, kind, at)`
