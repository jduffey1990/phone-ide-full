def pairs_summing_to(arr, target):
    return [(a, b) for i, a in enumerate(arr) for b in arr[i + 1:] if a + b == target]
