def problem_7_sort_by_value(data):
    return sorted(data.items(), key=lambda x: x[1], reverse=True)
