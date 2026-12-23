Two different operations happen to each record: a decision (keep it or not) and a transformation (record to title).
The decision has to read the `completed` flag, so it must run while the whole record is still in hand.
Once a record has been reduced to its title, the flag is gone and there is nothing left to decide with.
Filter first, then pick the field, and the survivors keep the order they arrived in.

The response here is already narrowed to one user by the query string.
The client only does the part of the filtering this request did not ask the server for.

Rule of thumb: filter on the full record, then map to the shape you want.
