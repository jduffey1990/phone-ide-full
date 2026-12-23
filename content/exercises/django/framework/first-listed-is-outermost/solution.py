def build_handler(middleware, view):
    handler = view
    for factory in reversed(middleware):
        handler = factory(handler)
    return handler
