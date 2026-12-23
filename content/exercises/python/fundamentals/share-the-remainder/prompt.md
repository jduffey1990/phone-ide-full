Split a bill among `people` in whole cents, so the shares add back to exactly the total.
Shares differ by at most one cent, larger shares first.

`split('100.00', 3)` returns `[Decimal('33.34'), Decimal('33.33'), Decimal('33.33')]`.
The current version loses a cent.
