def build_handler(middleware, view):
    handler = view
    for factory in middleware:
        handler = factory(handler)
    return handler
