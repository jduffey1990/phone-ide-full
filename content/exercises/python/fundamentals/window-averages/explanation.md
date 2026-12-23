There are `len(numbers) - window_size + 1` starting positions, so range() stops one past the last full window.
Each window is a slice, averaged with sum / size.
