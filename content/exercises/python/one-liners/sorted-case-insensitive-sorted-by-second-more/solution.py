from operator import itemgetter


def sorted_case_insensitive(words):
    return sorted(words, key=str.lower)


def sorted_by_second(pairs):
    return sorted(pairs, key=lambda p: p[1])


def sorted_by_second_no_lambda(pairs):
    return sorted(pairs, key=itemgetter(1))
