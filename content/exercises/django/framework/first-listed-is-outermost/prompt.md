`build_handler` turns a `MIDDLEWARE`-style list and a view into one callable, the way Django does at startup.

Each item in `middleware` is a factory: called with the next handler, it returns a handler.

As in `settings.MIDDLEWARE`, the first item must see the request first and the response last.
This version gets the order wrong. Fix it.
