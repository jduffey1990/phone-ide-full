Given a post id, fetch the post at `https://jsonplaceholder.typicode.com/posts/ID` and its comments at `https://jsonplaceholder.typicode.com/posts/ID/comments`.
Return the post with every field it came with, plus a new `comments` field holding the list of comments.
Each comment keeps only `id`, `name`, `email` and `body`: any other field on a comment is dropped.

```text
Input: 1
Post: {"id": 1, "title": "t"}
Comments: [{"postId": 1, "id": 10, "name": "n", "email": "e", "body": "b", "likes": 3}]
Output: {"id": 1, "title": "t", "comments": [{"id": 10, "name": "n", "email": "e", "body": "b"}]}
```
