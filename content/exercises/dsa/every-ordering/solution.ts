export function orderings<T>(items: T[]): T[][] {
  const result: T[][] = [];
  const path: T[] = [];
  const used = items.map(() => false);

  function visit(): void {
    if (path.length === items.length) {
      result.push([...path]);
      return;
    }
    for (let i = 0; i < items.length; i++) {
      if (used[i]) continue;
      used[i] = true;
      path.push(items[i]);
      visit();
      path.pop();
      used[i] = false;
    }
  }

  visit();
  return result;
}
