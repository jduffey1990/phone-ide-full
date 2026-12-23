Express's default query parser (`qs`) gives you strings, arrays when a key repeats (`?limit=1&limit=2`), and even objects for `?limit[a]=1`.
None of it has been checked.

`parseInt` is lenient in exactly the wrong ways: it reads leading digits and ignores the rest, so `"10abc"` is 10 and `"2.5"` is 2, and it calls `String()` on arrays, so `["5", "6"]` becomes `"5,6"` and then 5.
`|| 20` then also turns a real `0` into 20.
And with no upper bound, `?limit=1000000` asks your database for a million rows.

A strict test (`typeof` is string, and the whole string is digits) accepts only what you meant, and `Math.min(max, Math.max(min, n))` clamps the result into range.

Rule of thumb: parse query parameters strictly, then clamp; never pass them to a query unclamped.
In Hapi this is a Joi schema on the route, `Joi.number().integer().min(1).max(100).default(20)`, and `failAction` decides whether bad input is an error or a default.
