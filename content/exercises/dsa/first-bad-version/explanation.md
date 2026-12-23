There is no list here and no target value, only a question you can ask about any version.
What makes binary search work is not sorted data as such, it is that the answers are ordered: good, good, good, bad, bad, bad, flipping exactly once.
One check at the midpoint therefore settles a whole half.

If the midpoint is good, the first bad version is strictly after it: `lo` becomes `mid + 1`.
If the midpoint is bad, the first bad version is at the midpoint or before it.
The midpoint is still a candidate, so `hi` becomes `mid`, not `mid - 1`.
Throwing it away is the classic bug: when the midpoint is the first bad version, the search walks past the answer.

Because `hi` keeps a candidate, the loop runs while `lo < hi`, and stops when one version is left.
That version is the answer, with no final check needed, because the range always contains the first bad version: `hi` only ever moves onto bad versions and `lo` only moves past good ones.

A million versions take 20 checks, O(log n).
Rule of thumb: if a condition is false up to some point and true from there on, binary search finds the point; keep the midpoint when it is true, step past it when it is false.
