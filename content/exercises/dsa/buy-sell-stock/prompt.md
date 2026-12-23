`prices` is a list of integers: the price of one share on each day, in order.
You may buy on one day and sell on a later day.
Return the largest profit you can make, or 0 when no trade makes money.

The list may be empty.

```text
Input:  prices = [7, 1, 5, 3, 6, 4]
Output: 5

Input:  prices = [7, 6, 4, 3, 1]
Output: 0

Input:  prices = [2, 4, 1]
Output: 2
```

In the first example you buy at 1 and sell at 6.
In the last one the 1 comes too late to buy before the 4.

The list can hold 100,000 days, so aim for better than trying every pair of days.
