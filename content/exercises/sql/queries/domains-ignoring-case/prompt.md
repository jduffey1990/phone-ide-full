Count customers per email domain, the part after the `@`.
Domains are case-insensitive: `Example.com` and `example.com` are the same domain.
Customers without an email are left out.

In SQLite, `instr(s, '@')` gives the position of the `@`, and `substr(s, n)` gives the text from position `n` on.

Columns: `domain` (lowercase), `customers`, ordered by `customers` highest first, then `domain`.

Tables:

- `customers(id, name, email, city, referred_by, joined_on)`
