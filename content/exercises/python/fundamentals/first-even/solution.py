def first_even(arr):
    for x in arr:
        if x % 2 == 0:
            return x
    else:
        return -1
