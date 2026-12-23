You are given two lists of integers, `nums1` and `nums2`.
The values in `nums2` are all different, and every value in `nums1` also appears in `nums2`.

For each value in `nums1`, find where it sits in `nums2` and return the first value to its right there that is greater.
Use -1 when nothing to its right is greater.
Return the answers in the order of `nums1`.

```text
Input:  nums1 = [4, 1, 2], nums2 = [1, 3, 4, 2]
Output: [-1, 3, -1]

Input:  nums1 = [2, 4], nums2 = [1, 2, 3, 4]
Output: [3, -1]
```

In the first example, 1 is followed by 3, while 4 and 2 have nothing greater after them.
Both lists can be long, so avoid scanning `nums2` again for every value of `nums1`.
