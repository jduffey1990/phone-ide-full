from datetime import date, timedelta


def fill_missing_dates(data: list[dict], start: str, end: str) -> list[dict]:
    existing = {item["date"] for item in data}
    result = list(data)

    current = date.fromisoformat(start)
    stop = date.fromisoformat(end)
    while current <= stop:
        key = current.isoformat()
        if key not in existing:
            result.append({
                "date": key,
                "timestamp": key + "T05:00:00:000Z",
                "value": 0,
            })
        current += timedelta(days=1)

    result.sort(key=lambda item: item["date"])
    return result
