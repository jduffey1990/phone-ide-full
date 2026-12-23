`article_view` handles `/articles`: `GET` lists the articles and `POST` adds one.
Any other method falls through and returns `None`, which Django turns into a 500.

Answer every other method the way HTTP expects.
The response must also tell the client which methods this URL does accept, in the `Allow` header, as `"GET, POST"`.

A `PUT` or `DELETE` must not change `articles`.
