import re


def numbers_in(text: str) -> list[str]:
    return re.findall(r"\d+", text)
