Two neighbouring windows share all but two elements.
Moving the window one step right drops the element at its left edge and takes in the element just past its right edge, and everything in between is unchanged.

So sum the first `k` elements once, then for each step add the entering element and subtract the leaving one.
Every later window costs two operations, whatever `k` is.

Start the best from the first window's sum, not from 0.
With `[-1, -2, -3, -4]` every window is negative, and a best that starts at 0 would never be beaten.

Check the last window too.
The loop has to run until the right edge reaches the final element, and stopping one step early misses an answer that sits at the end.

O(n) time and O(1) extra space, against O(n * k) for re-summing each window.

Rule of thumb: when consecutive answers overlap, update the previous answer by what entered and what left instead of recomputing it.
