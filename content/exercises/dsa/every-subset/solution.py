def subsets(items: list) -> list[list]:
    result = []
    chosen = []

    def visit(i):
        if i == len(items):
            result.append(chosen[:])
            return
        visit(i + 1)
        chosen.append(items[i])
        visit(i + 1)
        chosen.pop()

    visit(0)
    return result
