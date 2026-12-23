Count, for each course, how many prerequisites it is still waiting on.
Courses waiting on nothing can be taken now, so they go in a queue.

Taking a course unlocks its dependents: each of their counts drops by one, and any that reach zero join the queue.
A course leaves the queue only after every one of its prerequisites did, so the order is valid.

If there is a cycle, every course on it waits on another course on it, so none of them ever reaches zero.
They never enter the queue, and the order comes out shorter than `n`.
That length check is the cycle detection, with no separate pass.
It has to cover the whole plan: a cycle among two courses makes the answer empty even when every other course could be taken.

This is Kahn's algorithm: O(courses + pairs) time and space, with no recursion.
A depth-first version is equally fast but goes one call deep per link in the longest chain, which a chain of thousands of courses can exhaust.

Rule of thumb: dependency order is a topological sort, and counting unmet prerequisites gives you the order and the cycle check together.
