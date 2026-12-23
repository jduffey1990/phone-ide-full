POST a new todo to `https://jsonplaceholder.typicode.com/todos` as JSON and return the created todo the server sends back.

Like the real API, the fake server in the tests only reads a body it is told is JSON, and answers `201 Created`.
An error status raises an error with the status in its message.

The HTTP function you are given works like the browser's `fetch`.
Right now the server receives something, but not your todo.
Fix it.
