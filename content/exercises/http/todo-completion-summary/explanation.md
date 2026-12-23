Three numbers go into the sentence, but only one of them needs a walk over the data.
The total is the length of the decoded list, which is already known.
The completed count is one pass that adds 1 for each record whose `completed` flag is true.
The remainder is the total minus that count, so counting the unfinished ones separately would walk the list a second time for a number you already have.

Deriving the third number also keeps the three consistent by construction: they cannot disagree, because only one of them was measured.

Rule of thumb: count one side of a yes or no split, and subtract to get the other.
