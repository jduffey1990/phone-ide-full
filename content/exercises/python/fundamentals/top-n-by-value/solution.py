def problem_9_top_n(data, n):
    return sorted(data.items(), key=lambda x: x[1], reverse=True)[:n]
