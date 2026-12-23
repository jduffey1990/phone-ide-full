import re


def matches_whole(s, pattern):
    return re.fullmatch(pattern, s) is not None


def replace_digits(s, repl):
    return re.sub(r"\d+", repl, s)


def split_on_non_alnum(s):
    return [p for p in re.split(r"[^A-Za-z0-9]+", s) if p]
