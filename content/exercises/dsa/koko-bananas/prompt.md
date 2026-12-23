Koko has some piles of bananas: `piles[i]` is the number of bananas in pile `i`.
She eats at a fixed speed of `k` bananas per hour.
Each hour she picks one pile and eats `k` bananas from it; if the pile has fewer than `k` left, she finishes it and eats nothing more that hour.

Given `piles` and a number of hours `h`, return the smallest whole-number speed `k` that lets her finish every pile within `h` hours.
There is at least one pile, and `h` is at least the number of piles, so some speed always works.

```text
Input:  piles = [3, 6, 7, 11], h = 8
Output: 4

Input:  piles = [30, 11, 23, 4, 20], h = 5
Output: 30

Input:  piles = [30, 11, 23, 4, 20], h = 6
Output: 23
```

A pile can hold a billion bananas, so trying every speed in turn is too slow.
