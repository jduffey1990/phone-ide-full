`Intl.RelativeTimeFormat` picks a pattern from the locale data based on the unit, the sign, and the plural category of the number.
With the default `numeric: "always"` it always uses the number: `-1` becomes `1 day ago` and `0` becomes `in 0 days`.
With `numeric: "auto"`, it first checks whether the locale has a special word for that exact offset (`yesterday`, `today`, `tomorrow`, `last week`) and uses the word when there is one.

The formatter does not do date math.
You still compute the whole-day difference yourself, in the time zone the user lives in, and pass the integer.

Rule of thumb: `numeric: "auto"` for UI copy, the default for logs and machine-ish text where `1 day ago` is clearer.
