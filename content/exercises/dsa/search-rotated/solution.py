def search_rotated(nums: list[int], target: int) -> int:
    if len(nums) == 0:
        return -1
    left, right = 0, len(nums) - 1

    def is_sorted(l, r):
        return l <= r

    def is_in(l, r, t):
        return t >= l and t <= r

    while left < right:
        middle = (left + right) // 2
        if is_sorted(nums[left], nums[middle]):
            if is_in(nums[left], nums[middle], target):
                right = middle
            else:
                left = middle + 1
        elif is_sorted(nums[middle], nums[right]):
            if is_in(nums[middle], nums[right], target):
                left = middle
            else:
                right = middle - 1

    return right if nums[right] == target else -1
