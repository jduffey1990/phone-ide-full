`Decimal("100.00") / 3` is `33.333...` to 28 significant digits, and quantizing each share to cents rounds every one of them the same way.
Three times `33.33` is `99.99`, and for `0.05` three ways each `0.0166...` rounds to `0.02`, inventing a cent.
Rounding errors do not cancel when every share rounds in the same direction.

Working in integer cents makes the arithmetic exact: `divmod(10000, 3)` is `(3333, 1)`, so everyone gets 3333 cents and the first one person gets one more.
The shares sum to `base * people + extra`, which is the total by the definition of `divmod`.

Rule of thumb: allocate money in the smallest unit as integers, and distribute the remainder explicitly.
