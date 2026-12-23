def unzipped(pairs):
    return list(zip(*pairs))


def transpose(matrix):
    return [list(row) for row in zip(*matrix)]


def dict_from_two_lists(keys, values):
    return dict(zip(keys, values))
