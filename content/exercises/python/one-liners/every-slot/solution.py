def slots(days: list, hours: list) -> list:
    return [f"{day} {hour}:00" for day in days for hour in hours]
