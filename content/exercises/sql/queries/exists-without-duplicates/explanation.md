Joining customers to their gear lines produces one row per line.
Linus bought a water filter and a headlamp, so he comes out twice.

`EXISTS (subquery)` is a semi-join: for each customer it asks "is there at least one row?" and stops at the first one it finds.
The customer row is emitted once or not at all, so there is nothing to deduplicate.

`SELECT DISTINCT c.name` after a join also gives the right answer here, but it does more work (build every match, then sort or hash to remove repeats), and it would merge two different customers who share a name.

Rule of thumb: when the other table only answers yes or no, use `EXISTS`, and keep joins for when you need its columns.
