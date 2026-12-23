import re


def swap_names(text: str) -> str:
    return re.sub(r"(\w+), (\w+)", r"\2 \1", text)
