def sums_to(candidates: list[int], target: int) -> list[list[int]]:
    nums = sorted(candidates)
    result = []
    path = []

    def visit(start, remaining):
        if remaining == 0:
            result.append(path[:])
            return
        for i in range(start, len(nums)):
            if nums[i] > remaining:
                break
            path.append(nums[i])
            visit(i, remaining - nums[i])
            path.pop()

    visit(0, target)
    return result
