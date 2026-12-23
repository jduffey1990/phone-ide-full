import re


def is_palindrome(s: str) -> bool:
    cleaned_text = re.sub(r'[^a-zA-Z0-9]', '', s)
    left, right = 0, len(cleaned_text) - 1
    while left <= right:
        left_low = cleaned_text[left].lower()
        right_low = cleaned_text[right].lower()
        if left_low != right_low:
            return False
        right -= 1
        left += 1

    return True
