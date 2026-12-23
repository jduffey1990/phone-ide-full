def divide_or_none(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return None


class AppError(Exception):
    pass


def raise_app_error(msg):
    raise AppError(msg)


def validate_positive(x):
    if x <= 0:
        raise ValueError(f"expected positive, got {x}")
    return x
