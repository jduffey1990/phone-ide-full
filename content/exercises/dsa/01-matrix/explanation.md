The obvious plan is to search outward from each 1 until it meets a 0.
That is one search per cell, and with a single 0 in the corner of a 100 by 100 grid most of those searches cross most of the grid: about 10,000 x 10,000 steps.

Turn the question around.
Instead of asking each 1 where its nearest 0 is, let every 0 announce itself outward.
Give every 0 a distance of 0 and put them all in a queue.
Take a cell from the queue, and for each neighbor that has no distance yet, set it to the current cell's distance plus one and queue it.

Why is the first distance a cell receives the right one?
A queue hands cells back in the order they went in, so all the distance 0 cells are processed before any distance 1 cell, all the 1s before any 2, and so on.
A cell is first reached from the closest ring that touches it, and any later arrival would be from the same ring or a farther one.
So a cell is written once and never needs correcting, and "has no distance yet" doubles as the visited check.

Each cell is queued once: O(rows x cols) time and space, no matter how few 0s there are.

Rule of thumb: "distance to the nearest one of many" is a single breadth-first search started from all of the targets, not a search from each asker.
