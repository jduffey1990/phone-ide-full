Given a post id, fetch `https://jsonplaceholder.typicode.com/comments?postId=ID` and return a pair: how many comments the post has, then each comment's `name` in the order the API sends them.

```text
Input: 1
Response: [{"id": 1, "postId": 1, "name": "first"}, {"id": 2, "postId": 1, "name": "second"}]
Output: [2, ["first", "second"]]
```
