import re


def find_all_numbers(s):
    return re.findall(r"\d+", s)


def find_all_words(s):
    return re.findall(r"\w+", s)


def first_number_or_none(s):
    m = re.search(r"\d+", s)
    return m.group() if m else None
