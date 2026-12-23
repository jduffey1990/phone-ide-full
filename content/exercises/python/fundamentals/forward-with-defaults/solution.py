def with_defaults(fn, **defaults):
    def call(*args, **kwargs):
        return fn(*args, **{**defaults, **kwargs})
    return call
