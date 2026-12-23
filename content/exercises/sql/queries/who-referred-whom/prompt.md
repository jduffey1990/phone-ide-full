`referred_by` holds the id of the customer who referred this one, or `NULL`.

List every customer with the name of whoever referred them.
Customers nobody referred still appear, with `NULL`.

Columns: `name`, `referred_by_name`, ordered by `name`.

| name | referred_by_name |
| --- | --- |
| Ada | NULL |
| Dana | Grace |
| ... | ... |

Tables:

- `customers(id, name, email, city, referred_by, joined_on)`
