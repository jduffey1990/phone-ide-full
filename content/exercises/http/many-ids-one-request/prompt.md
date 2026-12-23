Fetch several posts in one request: `https://jsonplaceholder.typicode.com/posts?id=3&id=1`.

Repeat `id` once per id, in the order given.
With no ids, make no request and return an empty list.

The stub sends every id in a single parameter, which this server reads as one id that matches nothing.
Fix it.
