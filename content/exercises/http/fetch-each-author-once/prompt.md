`posts` is a list of posts, each with a `userId`.
A user lives at `https://jsonplaceholder.typicode.com/users/<id>` and has a `name`.

Return a new list with a copy of each post, in the original order, with an added `author` holding its user's name.
Leave the posts you were given unchanged.

```text
Input:  posts = [{"id": 1, "userId": 2, "title": "a"}, {"id": 2, "userId": 2, "title": "b"}]
Output: [{"id": 1, "userId": 2, "title": "a", "author": "User 2"},
         {"id": 2, "userId": 2, "title": "b", "author": "User 2"}]
```

Ten posts by two users should cost two user requests, made at the same time.
