`iter(flat)` creates one iterator, an object holding a position in the list.
Passing that same object twice means `zip` calls `next` on it for the first slot and then again for the second slot, so each pair is two consecutive items.
`zip(flat, flat)` would instead make two independent iterators and pair every item with itself.

The assignment expression binds `it` while evaluating the first argument, and arguments evaluate left to right, so the second argument sees it.
`zip(*[iter(flat)] * 2)` is the older spelling of the same trick.

Rule of thumb: an iterator is a cursor, and sharing it shares the position.
