Every run ends somewhere, so ask a smaller question at each position: what is the best sum of a run that ends exactly here?
Such a run is either this number alone, or this number added to the best run ending one position earlier.
There is no third option, so the answer is the larger of those two, and it needs only the previous answer.

That turns the problem into one pass with two values: the best sum ending here, and the best seen anywhere so far.
This is Kadane's algorithm.
The first one restarts whenever the sum carried in is negative, because a negative prefix only drags the next number down.
It still crosses a dip when what came before outweighs it: in `[-1, 3, -1, 3]` the run 3, -1, 3 beats either 3 alone.

Start both values at the first number, not at 0.
The run cannot be empty, so for an all-negative list the answer is the least negative number, and a starting value of 0 would wrongly win.

O(n) time, O(1) space, against O(n^2) for summing every run.

Rule of thumb: for "best contiguous run", track the best one ending at the current position.
