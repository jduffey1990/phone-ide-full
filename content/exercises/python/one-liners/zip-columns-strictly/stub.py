SAMPLE = {
    "hourly": {
        "time": ["2025-06-01T00:00", "2025-06-01T01:00", "2025-06-01T02:00"],
        "temperature_2m": [14.2, None, 0.0],
    }
}


def hourly_rows(data):
    ...


def main():
    for time, temp in hourly_rows(SAMPLE):
        print(time, temp)
