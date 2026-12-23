The rest pattern `{ author, ...post }` pulls the embedded author out and copies the remaining fields into a new object, so the input is never touched.
Each post gets `authorId` in place of the object, and each author is written to `authors[author.id]`; a second post by the same author overwrites the key with the same data instead of adding a copy.

Order lives in `postIds` because the lookup table is for access by id, not for order: an object with integer-like keys iterates them in numeric order, so `{ 9, 7, 8 }` would come back as `7, 8, 9`.

In a Vue store this pays off twice.
A rename is one write to `authors[3].name`, and every row that renders `authors[post.authorId].name` updates, because each of them read that same reactive property.
And an update to one post replaces one entry, not an item in a nested array the whole list depends on.

Rule of thumb: nest for display in a `computed`, store flat by id.
