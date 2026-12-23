from collections import defaultdict


def problem_1_word_frequency(words):
    final = defaultdict(int)
    for word in words:
        final[word] += 1
    return dict(final)
