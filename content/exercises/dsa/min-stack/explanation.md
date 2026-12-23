A plain stack can answer "what is on top" in one step, but "what is the smallest" needs a scan, and a single remembered minimum goes stale the moment that value is popped.

The fix is to notice that the minimum of a stack depends only on what is in it, and a stack only ever returns to states it has been in before.
So record the minimum at every height.
Keep a second stack that rises and falls in step with the first: on push, it gets the smaller of the new value and its own current top; on pop, both pop.
The top of the second stack is always the minimum of everything below that point, so popping uncovers the previous minimum for free.

Duplicates are where a shortcut breaks.
Push 3 twice, pop once, and the minimum must still be 3.
Recording a minimum for every push, equal or not, keeps the two stacks the same height and makes that case fall out without special handling.

Every operation is one push, pop or peek: O(1) time, at the cost of O(n) extra space.
Rule of thumb: when a question about a stack must be answered in constant time, store the answer for each height alongside the values.
