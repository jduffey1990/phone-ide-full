A query string is an ordered list of name and value pairs, and nothing stops a name from appearing twice: `?id=3&id=1`.
Servers read that as a list.

A query string builder mirrors that list: one pair in, one `name=value` out.
Hand it a single pair whose value is the whole list and it encodes the list as one value, so `3,1` goes out as `id=3%2C1`, which a server that expects repeated keys reads as a single id that matches nothing.
Comma-separated lists are a valid convention too, but it has to be the one the server speaks.

The empty case matters more than it looks: `/posts?` with no `id` at all usually means "no filter", so an empty list of ids would fetch every post.

Rule of thumb: give the builder one pair per list item, and short-circuit an empty list before it turns into "everything".
