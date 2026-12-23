`bits` is a list of 0s and 1s.
Return the length of the longest contiguous run that holds as many 0s as 1s.

Return 0 when no run is balanced, including for an empty list.

```text
Input:  bits = [0, 1, 0]
Output: 2

Input:  bits = [0, 0, 1, 0, 1, 1]
Output: 6

Input:  bits = [1, 1, 1]
Output: 0
```

The list can hold 50,000 bits, so aim for one pass.
