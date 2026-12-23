def problem_15_sliding_window(numbers, window_size):
    return [
        sum(numbers[i:i + window_size]) / window_size
        for i in range(len(numbers) - window_size + 1)
    ]
