def three_sum(nums: list[int]) -> list[list[int]]:
    final = []
    ordered = sorted(nums)

    for i in range(0, len(ordered) - 2):
        left, right = i + 1, len(ordered) - 1
        while left < right:
            summed = ordered[left] + ordered[right]
            if summed + ordered[i] == 0:
                final.append([ordered[i], ordered[left], ordered[right]])
                left += 1
                right -= 1
            elif summed + ordered[i] > 0:
                copy = right
                while copy > left and ordered[copy] == ordered[right]:
                    copy -= 1
                right = copy
            else:
                copy = left
                while copy < right and ordered[copy] == ordered[left]:
                    copy += 1
                left = copy
    final = set(tuple(t) for t in final)
    return [list(t) for t in final]
