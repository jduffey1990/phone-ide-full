At startup Django builds a chain: each middleware instance is constructed with `get_response`, which is the next layer in, and the innermost layer calls the view.
Calling `self.get_response(request)` therefore runs every inner middleware and the view, and only then hands back a response.
By the time you look at that response, the order is already written.

Returning your own response instead of calling `get_response` cuts the chain at your layer.
Inner middleware and the view never see the request, while outer middleware still sees your `401` on the way out, so logging and security headers still apply.
`CsrfViewMiddleware` and `django.contrib.auth` login redirects work this way.

Rule of thumb: decide before you call `get_response`, and only post-process after it.
