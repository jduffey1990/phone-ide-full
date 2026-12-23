The starting code loads every post and every user, then returns one entry per post with the post's `title` and its `author`, the name of the user whose `id` equals the post's `userId`.

- posts: `https://jsonplaceholder.typicode.com/posts`
- users: `https://jsonplaceholder.typicode.com/users`

```text
Posts:  [{"userId": 1, "title": "first"}, {"userId": 9, "title": "orphan"}]
Users:  [{"id": 1, "name": "Leanne"}]
Output: [{"title": "first", "author": "Leanne"}, {"title": "orphan", "author": "unknown"}]
```

It works, but the users request does not start until the posts have fully arrived.
Make the two requests overlap.
