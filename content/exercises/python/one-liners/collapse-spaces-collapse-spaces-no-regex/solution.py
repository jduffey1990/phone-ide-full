import re


def collapse_spaces(s):
    return re.sub(r"\s+", " ", s).strip()


def collapse_spaces_no_regex(s):
    return " ".join(s.split())
