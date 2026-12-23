import re


def split_fields(text: str) -> list[str]:
    return re.split(r"[,;\s]+", text)
