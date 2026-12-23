A destructuring default has the same gap: in `const { company = {} } = user` the default applies to `undefined` only, so `null` comes through and `company.name` throws.
`user.company?.name ?? "none"` handles both: `?.` stops at `null` or `undefined`, and `??` falls back on exactly those two, leaving `0` and `""` alone where `||` would replace them.
