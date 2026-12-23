At any index the list splits into three parts: the left side, the element itself, and the right side.
Together they are the whole list, so the right side is the total minus the left side minus the element.

That removes the need to add up the right side at all.
Compute the total once.
Then walk the list with a running left sum that starts at 0, and at each index work out the right side by subtraction and compare.

The order inside the loop matters.
Compare first, then add the current element to the left sum.
Adding first puts the element on the left side of its own comparison.

Starting the left sum at 0 is what makes index 0 work: its left side is empty.
The same subtraction gives 0 for the right side of the last index.

Returning at the first match gives the leftmost index, which matters for a list like `[0, 0, 0]` where every index balances.

Two passes over the list, O(n) time and O(1) extra space, against O(n^2) for summing both sides at each index.

Rule of thumb: when you need the sum of "everything after here", keep the total and subtract what you have already passed.
