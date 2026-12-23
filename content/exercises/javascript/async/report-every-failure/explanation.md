`Promise.all` subscribes to every input and rejects as soon as any one rejects.
The other promises keep running, since nothing cancels them, but their results have nowhere to go: the combined promise is already settled.

`Promise.allSettled` never rejects.
It waits for every input and resolves to one record per input, in input order: `{ status: "fulfilled", value }` or `{ status: "rejected", reason }`.
Pairing the records with `ids` by index tells you which id failed.

Rule of thumb: `all` when one failure makes the whole result useless (all or nothing), `allSettled` when partial results are worth showing.
`any` resolves with the first success, and `race` settles with the first of anything.
