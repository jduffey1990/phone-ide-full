Django's class-based `View.dispatch` looks the handler up by name: `getattr(self, request.method.lower(), self.http_method_not_allowed)`.
When there is no method with that name, `http_method_not_allowed` returns `HttpResponseNotAllowed(self._allowed_methods())`, which is a 405 whose `Allow` header lists every method the class defines.
For function views, `@require_http_methods(["GET", "POST"])` does the same before your code runs.

The status code is a statement about what is wrong.
404 says the resource does not exist, so a client or a cache may forget the URL.
400 says the request body or parameters were bad, so the client retries with different data.
405 says the URL is fine and only the method is unsupported, and HTTP requires the `Allow` header with it so a client can recover.

Rule of thumb: never let a view fall off the end. Refuse unknown methods with 405 and `Allow`, or let the framework's dispatch do it for you.
