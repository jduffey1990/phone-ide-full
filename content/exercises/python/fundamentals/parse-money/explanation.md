`float()` raises ValueError on text it cannot read and TypeError on None.
Catching both turns a bad cell into `None`, which the caller can count as an error and move on.
Stripping `$` and `,` first is what lets formatted currency strings parse at all.
