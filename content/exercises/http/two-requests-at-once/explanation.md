Neither request needs anything from the other: the posts URL and the users URL are both known before any byte arrives.
Sent one after the other, the second request sits unsent while the first is on the wire, so the total time is the sum of the two.
Sent together, both are on the wire at once and the caller resumes when the slower one finishes: the total time is the longer of the two.

Only the join needs both answers, so it is the only step that waits for both.
Build a lookup from user id to name once, and each post is then a constant-time lookup instead of a scan of the users.

Results come back in the order the requests were listed, whichever answered first, so "posts first, users second" still holds.

Rule of thumb: when two requests in a row do not use each other's results, they should not be in a row.
