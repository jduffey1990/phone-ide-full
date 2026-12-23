def by_severity(entries: list) -> list:
    return sorted(entries, key=lambda e: ("ERROR", "WARN", "INFO").index(e["level"]))
