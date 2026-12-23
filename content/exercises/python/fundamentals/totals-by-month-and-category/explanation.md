`defaultdict(lambda: defaultdict(int))` makes a fresh inner defaultdict each time a new month appears.
The lambda is needed because the factory must be callable with no arguments and return a new object each time.
The result is converted back to plain dicts so callers never trigger accidental key creation.
