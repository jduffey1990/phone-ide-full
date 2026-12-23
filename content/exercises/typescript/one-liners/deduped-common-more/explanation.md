`deduped`: [...new Set(items)]
`common`: const lookup = new Set(b); return a.filter((x) => lookup.has(x)); b.includes(x) rescans b for every x
`union`: new Set([...a, ...b])
`hasDuplicates`: new Set(items).size !== items.length
