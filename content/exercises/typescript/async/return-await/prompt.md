`loadDraft` should resolve with the fallback when `load` fails.

It does not: the rejection reaches the caller anyway. Fix it with the smallest change.
