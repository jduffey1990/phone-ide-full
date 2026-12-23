from itertools import groupby


def group_consecutive(seq):
    return [(key, len(list(grp))) for key, grp in groupby(seq)]
