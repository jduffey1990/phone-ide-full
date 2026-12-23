export function subsets<T>(items: T[]): T[][] {
  const result: T[][] = [];
  const chosen: T[] = [];

  function visit(i: number): void {
    if (i === items.length) {
      result.push([...chosen]);
      return;
    }
    visit(i + 1);
    chosen.push(items[i]);
    visit(i + 1);
    chosen.pop();
  }

  visit(0);
  return result;
}
