def max_area(height: list[int]) -> int:
    left, right = 0, len(height) - 1
    best = 0
    while left < right:
        shorter = min(height[left], height[right])
        best = max(best, shorter * (right - left))
        if height[left] <= height[right]:
            left += 1
        else:
            right -= 1
    return best
