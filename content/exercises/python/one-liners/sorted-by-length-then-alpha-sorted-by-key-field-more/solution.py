def sorted_by_length_then_alpha(words):
    return sorted(words, key=lambda w: (len(w), w))


def sorted_by_key_field(dicts):
    return sorted(dicts, key=lambda d: d["name"])


def sorted_string(s):
    return sorted(s)
