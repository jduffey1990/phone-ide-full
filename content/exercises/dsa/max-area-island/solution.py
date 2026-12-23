def max_area_of_island(grid: list[list[int]]) -> int:
    best = 0
    check = ((0, 1), (1, 0), (-1, 0), (0, -1))
    R, C = len(grid), len(grid[0])

    def flip(sr, sc):
        if sr < 0 or sr >= R or sc < 0 or sc >= C or grid[sr][sc] == 0:
            return 0
        grid[sr][sc] = 0
        return 1 + sum(flip(sr + dr, sc + dc) for dr, dc in check)

    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] == 1:
                best = max(best, flip(i, j))
    return best
