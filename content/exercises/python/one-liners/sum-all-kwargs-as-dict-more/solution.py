def sum_all(*args):
    return sum(args)


def kwargs_as_dict(**kwargs):
    return kwargs


def call_with_list(fn, args):
    return fn(*args)


def call_with_dict(fn, kwargs):
    return fn(**kwargs)
