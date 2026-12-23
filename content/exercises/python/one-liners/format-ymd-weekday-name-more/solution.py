def format_ymd(dt):
    return dt.strftime("%Y-%m-%d")


def weekday_name(dt):
    return dt.strftime("%A")


def weekday_number(dt):
    return dt.weekday()
