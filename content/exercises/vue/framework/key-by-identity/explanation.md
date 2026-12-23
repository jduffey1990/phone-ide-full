When the list re-renders, Vue diffs the old children against the new ones by key and reuses the DOM element whose key matches.

With index keys, the old list is keys `0, 1, 2` and the new one is `0, 1`.
Key `0` still exists, so Vue keeps the first `<li>` and only patches its text from "Socks" to "Map"; key `1` keeps the second `<li>` and patches it to "Headlamp"; key `2` is gone, so the last `<li>` is removed.
The typed note lives in the second `<li>`'s `<input>` element, which Vue never touched, so it now sits next to "Headlamp".

With `row.id`, Vue sees that key `1` disappeared and removes exactly that element; the others keep their DOM and their notes.
The same goes for child components: their local state follows the key.

Rule of thumb: key by a stable id from the data.
Index keys are only safe for lists that never reorder, insert, or delete, and a fresh random key per render remounts every row every time.
