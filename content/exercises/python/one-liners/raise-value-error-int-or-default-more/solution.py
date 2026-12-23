def raise_value_error(msg):
    raise ValueError(msg)


def int_or_default(s, default):
    try:
        return int(s)
    except ValueError:
        return default


def error_message(fn):
    try:
        fn()
    except Exception as e:
        return str(e)
    return None
