Count the new members who joined in each month of 2017.
Members who joined in any other year are left out.

The editor starts with a placeholder `SELECT`: replace it with your query.

The check runs SQLite, where `strftime('%Y-%m', date_joined)` gives the month as text like `2017-03`.

Columns: `month` (like `2017-03`), `total_members`, ordered by `month`, earliest first.

Tables:

- `members(id, date_joined)`
