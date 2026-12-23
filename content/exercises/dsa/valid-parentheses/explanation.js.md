`Array.pop()` on an empty array returns `undefined` instead of throwing.
`undefined` matches no bracket, so comparing the popped value covers the empty-stack case without a separate check.
