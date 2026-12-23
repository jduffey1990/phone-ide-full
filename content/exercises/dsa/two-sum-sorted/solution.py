def two_sum_sorted(numbers: list[int], target: int) -> list[int]:
    left, right = 0, len(numbers) - 1

    while left < right:
        summed = numbers[left] + numbers[right]
        if summed == target:
            return [left + 1, right + 1]
        elif summed > target:
            right -= 1
        else:
            left += 1
