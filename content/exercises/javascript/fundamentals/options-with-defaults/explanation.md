A destructuring pattern in a parameter is applied to the argument.
With no argument, the argument is `undefined`, and destructuring `undefined` throws a TypeError before the body runs.

The `= {}` after the pattern is a parameter default: when the argument is `undefined`, the pattern destructures `{}` instead.
Inside the pattern, `port = 5432` applies only when that property is exactly `undefined`, so `port: 0` stays `0`.
`port: null` also stays `null`, which surprises people coming from `||`.

`options.port || 5432` would turn a real `0` into `5432`.

Rule of thumb: `function f({ a = 1, b = 2 } = {})` for every options parameter.
