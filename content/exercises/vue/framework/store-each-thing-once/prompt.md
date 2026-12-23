The API returns posts with their author embedded, and the same author appears under many posts.
Renaming an author in one post leaves the others stale.

Write `normalize(posts)`, which splits the posts and their embedded authors into lookup tables keyed by id:

```js
normalize([{ id: 7, title: "Hi", author: { id: 3, name: "Ada" } }])
// {
//   postIds: [7],
//   posts: { 7: { id: 7, title: "Hi", authorId: 3 } },
//   authors: { 3: { id: 3, name: "Ada" } },
// }
```

`postIds` keeps the order the API gave.
