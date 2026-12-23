A `Temperature` stores only `celsius`.
Add `fahrenheit`, which reads and writes through it.

- `new Temperature(100).fahrenheit` is `212`
- after `t.fahrenheit = 32`, `t.celsius` is `0`
- `Object.keys(t)` is `["celsius"]`: nothing else is stored
