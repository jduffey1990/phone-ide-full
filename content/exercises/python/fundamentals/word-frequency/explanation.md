A defaultdict calls its factory the first time a missing key is read, stores the result under that key, and hands it back.
With int the factory returns 0, so `counts[word] += 1` works on a word you have never seen.
Rule of thumb: use defaultdict(int) to count and defaultdict(list) to group.
