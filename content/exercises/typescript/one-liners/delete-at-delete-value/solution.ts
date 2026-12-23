export function deleteAt(items: number[], i: number): void {
  items.splice(i, 1);
}

export function deleteValue(items: number[], value: number): void {
  items.splice(items.indexOf(value), 1);
}
