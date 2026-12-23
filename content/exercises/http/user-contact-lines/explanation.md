The HTTP body is text, and decoding it as JSON turns an array of objects into a list of records in the same order.
After that step there is nothing left to parse: each record already has `name` and `email` as plain fields.
So the whole task is one pass that maps a record to a string, and the order of the output is the order of the response for free.

The function takes its fetch function as a parameter.
That is what lets a test hand in a canned response and count the requests, with no network involved.

Rule of thumb: decode once at the edge, then treat the response as ordinary data.
