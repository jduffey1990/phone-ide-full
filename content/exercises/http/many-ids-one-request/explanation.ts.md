`URLSearchParams.append` adds a pair; `set` replaces every pair with that name by one; the object constructor `new URLSearchParams({ id: ... })` gives one pair per property.
On the reading side, `searchParams.getAll("id")` returns every value and `get` only the first.
