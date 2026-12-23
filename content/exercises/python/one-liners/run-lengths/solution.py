from itertools import accumulate, chain, combinations, groupby, islice, pairwise, permutations, product, zip_longest


def run_lengths(text: str) -> list[tuple[str, int]]:
    return [(char, len(list(run))) for char, run in groupby(text)]
