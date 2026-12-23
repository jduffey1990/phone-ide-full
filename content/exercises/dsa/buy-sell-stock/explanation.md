If you sell on a given day, the best day to have bought is the cheapest day before it.
So the sale day is the only real choice, and each candidate needs one number: the lowest price seen so far.

Walk the days once.
At each day, lower the running minimum if today is cheaper, then take today's price minus that minimum as the profit of selling today.
Keep the largest profit you have seen.

The minimum only ever looks backwards, which is what makes "buy before you sell" hold without any extra check.
In `[2, 4, 1]` the 1 becomes the minimum only after the 4 has been passed, so it can never be paired with it.

Starting the best profit at 0 covers the falling market and the empty list: not trading is always allowed.

The best trade does not have to use the lowest price overall.
In `[3, 8, 1, 4]` the answer is 5, from 3 to 8, even though 1 is cheaper.

One pass, O(n) time, O(1) extra space, against O(n^2) for every pair of days.

Rule of thumb: when the answer pairs each position with the best thing before it, carry that best thing along instead of looking back.
