def transitivity_relations(str_arr: list[str]) -> str:
    matrix = [[int(cell) for cell in row[1:-1].split(",")] for row in str_arr]
    n = len(matrix)

    reach = [row[:] for row in matrix]
    for via in range(n):
        for start in range(n):
            if not reach[start][via]:
                continue
            for end in range(n):
                if reach[via][end]:
                    reach[start][end] = 1

    missing = [
        f"({start},{end})"
        for start in range(n)
        for end in range(n)
        if start != end and reach[start][end] and not matrix[start][end]
    ]
    return "-".join(missing) if missing else "transitive"
