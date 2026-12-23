An insertion-ordered map gives each key a slot the first time it is set.
Setting the same key again overwrites the value in that slot and leaves the slot where it is.

So feed the changes in, keyed by id, in arrival order.
The first change for an id claims its place in line; every later change for that id overwrites what sits there.
The map ends with one entry per id, in first-seen order, holding the last change: exactly the coalesced burst, and its values are the answer.

The two halves of the requirement pull in opposite directions, which is why hand-written versions go wrong.
Keeping a "seen" set and skipping repeats gets the order right but keeps the first value.
Removing the old entry before adding the new one keeps the latest value but moves the id to the back.

Compare with an LRU cache, which deletes before setting precisely to move a key to the end; here you want the key to stay put.

Rule of thumb: "last value wins, first position stays" is exactly what repeated sets on an ordered map do.
