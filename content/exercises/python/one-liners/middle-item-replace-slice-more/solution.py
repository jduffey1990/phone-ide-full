def middle_item(arr):
    return arr[len(arr) // 2]


def replace_slice(arr, i, j, new):
    arr[i:j] = new


def delete_slice(arr, i, j):
    del arr[i:j]
