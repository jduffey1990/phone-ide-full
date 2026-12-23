`zip` pulls from each iterator in turn and stops at the first one that raises `StopIteration`, discarding nothing it has not read and reporting nothing.
With `strict=True` (Python 3.10+), when one input ends it checks that every other input also ends right there, and raises `ValueError` if not.
The check happens at the end, so the pairs before the mismatch have already been produced.

Rule of thumb: if the inputs are supposed to line up, say so with `strict=True`.
