`cycle(agents)` yields the agents in order forever, caching them the first time through.
`zip` pulls one item from each input per pair and stops as soon as any input is exhausted.
The tickets run out, so the infinite cycle is never fully consumed.

`list(cycle(...))` on its own never returns.

Rule of thumb: pair an infinite iterator with a finite one and let `zip` set the length.
