def pairwise_diffs(arr):
    return [b - a for a, b in zip(arr, arr[1:])]
