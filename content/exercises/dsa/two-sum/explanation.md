For each number the partner is fixed: `target - number`.
So the only question at each step is "have I already walked past the partner, and where was it?", which is a lookup by value.
Keep a map from value to index as you go, and each step is one lookup and one store.

The order of those two matters.
Look for the partner first, then store the current number.
If you store first, `[3, 2, 4]` with target 6 finds the 3 itself as its own partner.
Looking first still handles `[3, 3]`: the first 3 is already in the map when the second arrives.

Sorting would let two pointers find the values, but it throws away the indices the answer needs.

One pass, O(n) time, O(n) extra space, against O(n^2) for trying every pair.
