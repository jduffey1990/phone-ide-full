Route chat commands:

- `go <direction>` returns `'moving <direction>'`, exactly one direction
- `take <item> [more items...]` returns `'taking <count>'`, at least one item
- `quit` or `exit` returns `'bye'`
- anything else returns `'unknown'`

Words are separated by any amount of whitespace.
`route('take key lamp')` returns `'taking 2'`, and `route('go north fast')` returns `'unknown'`.
