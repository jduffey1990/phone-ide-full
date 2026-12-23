`draftOf(doc)` returns a copy that can be edited freely, at any depth, without changing `doc`.

`doc` has nested objects, arrays, and a `Date` in `createdAt`, which must still be a `Date` in the copy.
