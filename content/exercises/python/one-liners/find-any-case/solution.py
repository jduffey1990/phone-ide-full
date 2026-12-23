import re


def find_any_case(text: str, word: str) -> list[str]:
    return re.findall(word, text, re.IGNORECASE)
