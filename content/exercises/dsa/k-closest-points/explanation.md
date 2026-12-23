This is the capped group from "Kth largest element" with the direction turned around.
There you kept the k largest, so the member to evict on overflow was the smallest, and a heap with the smallest on top did it.
Here you keep the k smallest distances, so the member to evict is the largest, and the heap must hold the farthest point on top.

Push each point, and when the heap holds k + 1, pop.
What leaves is the farthest of the group, a point with k others nearer than it, so it cannot be in the answer.
Whatever is left at the end is the answer, in no particular order.

The heap orders points by distance, but the true distance is never needed.
The square root is increasing, so x*x + y*y ranks points exactly as the distance does, with no root and no floating point.
Squaring also takes care of negative coordinates.

O(n log k) time and O(k) space.

Rule of thumb: the heap's top is the one you evict, so to keep the k smallest put the largest on top.
