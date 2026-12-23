export function findProvinces(isConnected: number[][]): number {
  const n = isConnected.length;
  const visited = new Array(n).fill(false);
  let provinces = 0;

  for (let start = 0; start < n; start++) {
    if (visited[start]) continue;
    provinces++;

    visited[start] = true;
    const reached = [start];
    for (let i = 0; i < reached.length; i++) {
      const city = reached[i];
      for (let neighbor = 0; neighbor < n; neighbor++) {
        if (isConnected[city][neighbor] === 1 && !visited[neighbor]) {
          visited[neighbor] = true;
          reached.push(neighbor);
        }
      }
    }
  }
  return provinces;
}
