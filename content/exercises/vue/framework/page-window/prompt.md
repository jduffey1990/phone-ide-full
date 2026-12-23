Write the core of a `usePagination` composable: from `{ total, pageSize, page }` return what a pager needs.

```js
pageInfo({ total: 23, pageSize: 10, page: 3 })
// { page: 3, pageCount: 3, from: 21, to: 23, hasPrev: true, hasNext: false }
```

- `from` and `to` are 1-based item numbers for "Showing 21-23 of 23".
- A page past the end (say rows were deleted) becomes the last page; a page below 1 becomes 1.
- With no items: `{ page: 1, pageCount: 1, from: 0, to: 0, hasPrev: false, hasNext: false }`.
