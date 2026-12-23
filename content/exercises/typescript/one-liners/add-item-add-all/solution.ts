export function addItem(items: number[], item: number): void {
  items.push(item);
}

export function addAll(items: number[], more: number[]): void {
  items.push(...more);
}
