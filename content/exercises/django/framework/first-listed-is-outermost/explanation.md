`BaseHandler.load_middleware` walks `reversed(settings.MIDDLEWARE)`.
It starts with the view as the handler and wraps it in the last middleware, then wraps that in the one before, and so on.
The last wrap applied is the first entry in the list, so it is the outermost layer: it gets the request before anyone and the response after everyone.

That is why the order in settings is load-bearing.
`SessionMiddleware` comes before `AuthenticationMiddleware` because authentication reads `request.session`, which only exists once the session layer has run on the way in.
`SecurityMiddleware` sits first so its headers land on every response, including ones produced by layers further in.

Rule of thumb: read `MIDDLEWARE` top to bottom for the request and bottom to top for the response.
