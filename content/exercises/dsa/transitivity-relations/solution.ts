export function transitivityRelations(strArr: string[]): string {
  const matrix = strArr.map((row) => row.slice(1, -1).split(",").map(Number));
  const n = matrix.length;

  const reach = matrix.map((row) => [...row]);

  for (let via = 0; via < n; via++) {
    for (let from = 0; from < n; from++) {
      if (!reach[from][via]) continue;
      for (let to = 0; to < n; to++) {
        if (reach[via][to]) reach[from][to] = 1;
      }
    }
  }

  const missing: string[] = [];
  for (let from = 0; from < n; from++) {
    for (let to = 0; to < n; to++) {
      if (from !== to && reach[from][to] && !matrix[from][to]) {
        missing.push(`(${from},${to})`);
      }
    }
  }

  return missing.length > 0 ? missing.join("-") : "transitive";
}
