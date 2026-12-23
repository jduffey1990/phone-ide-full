def problem_6_filter_dict(data, threshold):
    return {key: value for key, value in data.items() if value > threshold}
