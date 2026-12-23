export function orangesRotting(grid: number[][]): number {
  const rows = grid.length;
  const cols = grid[0].length;
  const steps = [
    [0, 1],
    [1, 0],
    [0, -1],
    [-1, 0],
  ];

  let rotten: number[][] = [];
  let fresh = 0;
  for (let r = 0; r < rows; r++) {
    for (let c = 0; c < cols; c++) {
      if (grid[r][c] === 2) rotten.push([r, c]);
      else if (grid[r][c] === 1) fresh++;
    }
  }

  let minutes = 0;
  while (rotten.length > 0 && fresh > 0) {
    const next: number[][] = [];
    for (const [r, c] of rotten) {
      for (const [dr, dc] of steps) {
        const nr = r + dr;
        const nc = c + dc;
        if (nr < 0 || nr >= rows || nc < 0 || nc >= cols) continue;
        if (grid[nr][nc] !== 1) continue;
        grid[nr][nc] = 2;
        fresh--;
        next.push([nr, nc]);
      }
    }
    rotten = next;
    minutes++;
  }
  return fresh > 0 ? -1 : minutes;
}
