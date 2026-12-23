def summarize(row, defaults):
    name, *scores = row
    avg = sum(scores) / len(scores) if scores else 0.0
    return {**defaults, "name": name, "avg": float(avg), "passed": avg >= 60}
