Load a user from `https://jsonplaceholder.typicode.com/users/<id>` and return it on success.

On an error status, raise an error with the server's `message` when the error body is JSON that has one, and `HTTP <status>` otherwise.

The HTTP function you are given works like the browser's `fetch`.
Right now an error page that is not JSON, like a proxy's HTML `502`, produces the wrong error.
