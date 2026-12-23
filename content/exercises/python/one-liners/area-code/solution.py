import re


def area_code(text: str) -> str | None:
    found = re.search(r"\((\d{3})\)", text)
    return found.group(1) if found else None
