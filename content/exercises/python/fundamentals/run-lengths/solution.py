from itertools import groupby


def run_lengths(s):
    return [(k, len(list(g))) for k, g in groupby(s)]
