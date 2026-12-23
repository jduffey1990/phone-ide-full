from operator import itemgetter


def by_name(people: list) -> list:
    return sorted(people, key=itemgetter("last", "first"))
