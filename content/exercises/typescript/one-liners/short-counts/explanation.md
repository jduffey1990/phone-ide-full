`Intl.NumberFormat` looks up the locale's data (CLDR) for compact patterns.
For `en-US` that data says thousands use `K`, millions `M`, billions `B`, and the number is rounded to about two significant digits, with a trailing `.0` dropped.
So `15300` is `15K`, not `15.3K`, and `1000` is `1K`.

Hand-rolled division gets these details wrong one at a time: `toFixed(1)` keeps the `.0`, and a fixed threshold never moves on to `M`.
Pass an explicit locale so the output does not depend on the device: `de-DE` would give `1500` as `1500` and `1.5M` as `1,5 Mio.`.

Rule of thumb: anything a person reads (numbers, currency, dates, lists) goes through `Intl` with an explicit locale.
Build a formatter once and reuse it when formatting in a loop: construction is the expensive part.
