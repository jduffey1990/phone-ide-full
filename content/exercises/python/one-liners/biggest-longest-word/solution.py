def biggest(nums: list[int]) -> int:
    return max(nums)


def longest_word(words: list[str]) -> str:
    return max(words, key=len)
