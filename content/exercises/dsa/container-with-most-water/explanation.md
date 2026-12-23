The water a pair holds is the shorter wall's height times the distance between the two walls.
Start with the widest pair there is, the two ends, and ask which wall is worth giving up.

Keep the shorter wall and move the taller one inward, and every container you can reach is narrower and still capped by that same shorter wall, so none of them beats what you already have.
That means the shorter wall has already seen its best partner.
Drop it: move the pointer on the shorter side inward, and record the area at each step.

Each step discards one wall for good, so the pointers meet after n - 1 steps.
That is O(n) time and O(1) space, against O(n^2) for every pair.

When the two walls are equal it does not matter which one moves.
Any better container needs both walls taller than these, so both will be passed eventually.

Rule of thumb: with two pointers closing in, move the one that is the bottleneck, because the other one cannot improve anything while it stays.
