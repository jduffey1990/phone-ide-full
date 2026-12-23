Times are minutes since midnight.
Given a list of busy meetings, each a `[start, end]` pair, and the start and end of the working day, return the free gaps inside the day as `[start, end]` pairs, in order.

The meetings come in any order and may overlap, sit inside one another, touch, or run past either end of the day.
A gap of zero length is not a gap.
Leave the input unchanged.

```text
Input:  busy = [[600, 660], [540, 570], [630, 700]], day = 540 to 720
Output: [[570, 600], [700, 720]]

Input:  busy = [[540, 700], [560, 580]], day = 540 to 720
Output: [[700, 720]]

Input:  busy = [], day = 540 to 720
Output: [[540, 720]]
```
