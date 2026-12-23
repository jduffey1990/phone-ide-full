JavaScript has three equality algorithms, and different APIs pick different ones.

- `===`, Strict Equality: `NaN !== NaN`, because IEEE 754 defines NaN as unequal to everything, itself included. `0 === -0`.
- `Object.is`, SameValue: `NaN` is `NaN`, but `0` and `-0` differ. They are different bit patterns, and `1 / 0` versus `1 / -0` tells them apart.
- SameValueZero: like SameValue, except `0` equals `-0`. Used by `includes`, Map keys, and Set membership.

`indexOf` and `lastIndexOf` use `===`, so they can never find NaN.
A `some(x => Object.is(x, value))` version finds NaN but misses `-0`.

Rule of thumb: `includes` for membership, `Number.isNaN(x)` to test one value, and never `x === NaN`, which is always false.
