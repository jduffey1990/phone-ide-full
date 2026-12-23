GET a URL and return its body parsed from JSON, so a JSON object comes back as a mapping and an array as a list.

The function that makes the request is a parameter that defaults to the real one.
Go through that parameter, never the real one directly: the tests hand in a fake that returns a canned body, so nothing touches the network.

What the parameter is depends on the language.
In Python it is an opener like the standard library's: called with the URL, it returns a response whose `read()` gives the body as bytes, and which is a context manager that closes the connection on exit.
In TypeScript and JavaScript it works like `fetch`.

The response must be finished with by the time you return: closed in Python, its body read in TypeScript and JavaScript.

```text
Input:  a URL whose body is {"id": 1, "name": "ada"}
Output: {"id": 1, "name": "ada"}
```

In Python, Run uses an in-memory opener too, because the phone's Python has no sockets.
In TypeScript and JavaScript, Run makes a real request.
