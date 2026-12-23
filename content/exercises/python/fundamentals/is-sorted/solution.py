def is_sorted(arr):
    return all(a <= b for a, b in zip(arr, arr[1:]))
