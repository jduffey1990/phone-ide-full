import re


def date_parts(text: str) -> dict[str, str]:
    return re.fullmatch(r"(?P<year>\d{4})-(?P<month>\d{2})-(?P<day>\d{2})", text).groupdict()
