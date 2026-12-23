Some customers signed up twice with the same email typed differently: different capitals, or stray spaces.

List each email used by more than one customer, normalized to lowercase without surrounding spaces, with how many accounts use it.
Customers with no email are not duplicates of each other.

Columns: `email`, `accounts`, ordered by `email`.

Tables:

- `customers(id, name, email, city, referred_by, joined_on)`
