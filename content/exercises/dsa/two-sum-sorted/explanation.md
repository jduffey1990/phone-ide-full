Put one index on the smallest number and one on the largest, and look at their sum.
Because the list is sorted, each index can only change the sum in one direction: moving the left one right makes the sum bigger, moving the right one left makes it smaller.

So the sum tells you which index to move.
Too small: the left number cannot be part of the answer, since it is already paired with the largest number still in play, so step left forward.
Too big: by the same argument the right number is out, so step right back.
Equal: that is the pair.

Every step discards one number for good, so the two indices meet after at most n steps.
That is O(n) time and O(1) extra space, where the unsorted version of this problem has to spend O(n) space on a map.

The answer is in positions counted from 1, so add one to each index on the way out.

Rule of thumb: on sorted input, when one end can only raise a quantity and the other can only lower it, two pointers moving inward replace the lookup table.
