Booked seats go in a set and work as dict keys, and a seat never changes once made.
Right now `{Seat('A', 1)}` raises `TypeError: unhashable type`.

Fix the class so seats with the same row and number are the same key, and changing a seat's fields raises an error.
