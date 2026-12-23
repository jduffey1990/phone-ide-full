import collections


def update_matrix(mat: list[list[int]]) -> list[list[int]]:
    R, C = len(mat), len(mat[0])
    final = [[-1] * C for _ in range(R)]
    q = collections.deque()
    for r in range(R):
        for c in range(C):
            if mat[r][c] == 0:
                final[r][c] = 0
                q.append((r, c))

    while q:
        curr_row, curr_column = q.popleft()
        for dr, dc in ((0, 1), (1, 0), (-1, 0), (0, -1)):
            if (
                0 <= curr_row + dr < R
                and 0 <= curr_column + dc < C
                and final[curr_row + dr][curr_column + dc] == -1
            ):
                final[curr_row + dr][curr_column + dc] = final[curr_row][curr_column] + 1
                q.append((curr_row + dr, curr_column + dc))
    return final
