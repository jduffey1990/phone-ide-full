Everything comes from three numbers, so there is no second piece of state to fall out of sync.

`Math.ceil(total / pageSize)` counts the partial last page; `Math.floor` would hide the last 3 of 23 rows.
`Math.max(1, ...)` keeps an empty list on page 1 of 1 instead of page 1 of 0.
The clamp, `min(max(1, page), pageCount)`, is the part people skip: the page number usually comes from the URL or from before a delete, and both can point past the end.
`to` is capped at `total` because the last page is short.

In a composable the inputs are refs and the result is one `computed(() => pageInfo(...))`.
Write the clamped page back to the URL only if you want the address bar corrected; the view is already right.

Rule of thumb: store the minimum, derive the rest, and clamp anything that came from outside.
