from collections import Counter


def word_freq(text):
    words = text.lower().split()
    return dict(Counter(words).most_common())
