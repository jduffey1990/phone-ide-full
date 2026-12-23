Leaving one element out splits the list into what comes before it and what comes after it.
The answer at that position is the product of the first part times the product of the second.

Both parts can be carried as running products.
Walk forward with a product that starts at 1: at each position write the product so far into the answer, then multiply the current element in.
That fills every position with the product of everything before it.
Walk backward with a second product that starts at 1: multiply the answer at each position by the product so far, then multiply the current element in.
That brings in everything after it.

In both passes the order is the same: use the running product first, then update it.
Updating first puts the element into its own answer.

Starting each running product at 1 is what handles the ends.
The first element has nothing before it and the last has nothing after it, and an empty product is 1.

Zeros need no special case, which is the reason to avoid division.
Dividing the total product by each element fails on a zero.
Here a single zero makes every answer 0 except its own position, and two zeros make every answer 0, because the running products just carry the zero along.

Two passes, O(n) time, and no extra space beyond the answer itself.

Rule of thumb: "everything except position i" is a prefix before i combined with a suffix after i.
