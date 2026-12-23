Fetch every comment, one page at a time, from:

`https://jsonplaceholder.typicode.com/comments?_page=N&_limit=PER_PAGE` for N = 1, 2, 3, ...

Each page is a JSON array of comments.
Do not make a request that cannot return anything: with 25 comments and 10 per page, that is exactly 3 requests.
