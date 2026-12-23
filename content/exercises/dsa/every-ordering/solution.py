def orderings(items: list) -> list[list]:
    result = []
    path = []
    used = [False] * len(items)

    def visit():
        if len(path) == len(items):
            result.append(path[:])
            return
        for i, item in enumerate(items):
            if not used[i]:
                used[i] = True
                path.append(item)
                visit()
                path.pop()
                used[i] = False

    visit()
    return result
