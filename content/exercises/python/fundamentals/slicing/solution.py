def slice_report(seq):
    return {
        "reversed": seq[::-1],
        "evens": seq[::2],
        "odds": seq[1::2],
        "last_three": seq[-3:],
    }
