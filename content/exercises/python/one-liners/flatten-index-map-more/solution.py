def flatten(nested):
    return [x for sub in nested for x in sub]


def index_map(arr):
    return {v: i for i, v in enumerate(arr)}


def lengths_set(words):
    return {len(w) for w in words}
