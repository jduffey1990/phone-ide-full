`res.headers.get(name)` is case-insensitive and returns `null` when the header is absent.
Convert with care: `Number(null)` and `Number("")` are both `0`, so a missing header turns into "retry now" unless you check for `null` first.
`Number("Wed, 21 Oct 2015 07:28:00 GMT")` is `NaN`, and `Math.min(NaN, cap)` is `NaN`, so the date form needs its own check as well.
`hint || fallback` on the parsed number would also throw away a legitimate `0`.
