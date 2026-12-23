import re


def is_zip(text: str) -> bool:
    return bool(re.fullmatch(r"\d{5}", text))
