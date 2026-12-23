Given a list of daily temperatures, return a list `answer` of the same length where `answer[i]` is the number of days you have to wait after day `i` for a warmer temperature.

If no later day is warmer, `answer[i]` is 0.
A day with the same temperature is not warmer.

```text
Input:  [73, 74, 75, 71, 69, 72, 76, 73]
Output: [1, 1, 4, 2, 1, 1, 0, 0]

Input:  [30, 40, 50, 60]
Output: [1, 1, 1, 0]

Input:  [90, 80, 70]
Output: [0, 0, 0]
```

There can be 100,000 days.
