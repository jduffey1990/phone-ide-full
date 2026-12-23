Given a list of integers `nums`, return a list of the same length where each position holds the product of every element except the one at that position.

Do not use division.
The list has at least one element, and the product of no elements is 1.

```text
Input:  nums = [1, 2, 3, 4]
Output: [24, 12, 8, 6]

Input:  nums = [-1, 1, 0, -3, 3]
Output: [0, 0, 9, 0, 0]

Input:  nums = [5]
Output: [1]
```

The list can hold 100,000 numbers, so aim for better than multiplying the rest of the list at every position.
