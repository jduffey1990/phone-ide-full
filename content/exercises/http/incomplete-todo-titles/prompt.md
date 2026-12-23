Given a user id, fetch `https://jsonplaceholder.typicode.com/todos?userId=ID` and return the titles of the todos that are not completed, in the order the API sends them.

```text
Input: 1
Response: [{"title": "write", "completed": false}, {"title": "read", "completed": true}, {"title": "ship", "completed": false}]
Output: ["write", "ship"]
```
