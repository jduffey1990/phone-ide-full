def evens_forever():
    n = 0
    while True:
        yield n
        n += 2
