A binary heap is a complete binary tree stored in an array: the children of index `i` are at `2i + 1` and `2i + 2`, and every parent comes before its children in the heap's order.
That rule puts the smallest item at index 0 and says nothing else about the order of the rest.

Taking index 0 away and sliding everything one slot left is O(n), and worse, it changes every index, so every parent now has different children.
The array is no longer a heap, and the next pop returns whatever happens to be at the front.

The real pop keeps the shape and repairs one path.
Remove the last item, which keeps the tree complete, and put it at the root.
Then sift it down: compare it with its children, swap it with the smaller one, and repeat from there until neither child is smaller.
Each step goes down one level, so a pop is O(log n).

Two details carry the weight.
The swap must be with the smaller child: lifting the larger one would put it above its smaller sibling.
And when the heap held a single item, removing the last item already removed the top, so writing it back to index 0 would bring it back to life.

Rule of thumb: push sifts up, pop moves the last leaf to the root and sifts down, and both touch only one root-to-leaf path.
