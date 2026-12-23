All the rotten oranges spread at the same time, so the search has to start from all of them at the same time.
Put every rotten orange in the queue before the first step, and count the fresh ones while you are scanning.

Then run the queue one round at a time.
A round takes exactly the oranges that were in the queue when the round began, rots their fresh neighbors, and queues those neighbors for the next round.
One round is one minute, because everything queued in a round was rotted by the round before it.

Running one search per rotten orange and combining the results gets the wrong picture: an orange between two sources rots when the nearer one reaches it, and the sources do not wait for each other.

Two details fix the count.
Stop as soon as the fresh count reaches zero, or the last round, which finds nothing left to rot, adds a minute that never happened.
With no fresh oranges at the start the loop never runs and the answer is 0.

If the queue empties while the fresh count is still above zero, the oranges left are walled off, and the answer is -1.

Each cell enters the queue at most once: O(rows x cols) time and space.

Rule of thumb: "how long until it has spread everywhere" from several starting points is one breadth-first search seeded with all of them, counted in rounds.
