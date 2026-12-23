The connections to add are exactly the pairs where X can get to Y in some number of hops but the matrix has no direct X to Y.
So the work is computing reachability, then comparing it with the input.

Keep a second matrix, reach, that starts as a copy of the input.
Then take the nodes one at a time as the allowed middle stop, called via.
For every pair, if `from` reaches via and via reaches `to`, mark `from` as reaching `to`.

After the pass for via = 0, reach holds every route whose only stop in between is node 0.
After the pass for via = 1, it holds every route whose stops in between are drawn from nodes 0 and 1, because the second pass builds on the finished first one.
After the last pass, any set of stops is allowed, which is full reachability.

That argument needs each pass to finish before the next begins, so via has to be the outermost loop.
With via innermost, each pair is looked at once, at a moment when the routes it depends on may not have been found yet.
A chain 0 to 2 to 1 to 3 shows it: the pair (0, 3) needs 0 to 1, which itself goes through 2, and a single sweep reaches (0, 3) before (0, 1) is known.

Checking only two-hop pairs is the other common miss: closing them creates new pairs, and a three-hop chain needs its end-to-end connection too.

To build the answer, walk rows and then columns and collect each pair that is reachable, is not in the input and is not a node to itself.
That walk already visits pairs sorted by first node and then second, so no sort is needed.
An empty collection means the matrix was transitive.

Three nested loops over N nodes: O(N^3) time, O(N^2) space.

Rule of thumb: this is Warshall's algorithm, and the loop order is middle, from, to.
