export class MinHeap<T> {
  private items: T[] = [];
  private readonly less: (a: T, b: T) => boolean;

  constructor(less: (a: T, b: T) => boolean) {
    this.less = less;
  }

  get size(): number {
    return this.items.length;
  }

  peek(): T | undefined {
    return this.items[0];
  }

  push(item: T): void {
    const items = this.items;
    items.push(item);
    let i = items.length - 1;
    while (i > 0) {
      const parent = (i - 1) >> 1;
      if (!this.less(items[i], items[parent])) break;
      [items[i], items[parent]] = [items[parent], items[i]];
      i = parent;
    }
  }

  pop(): T | undefined {
    const items = this.items;
    const top = items[0];
    const last = items.pop();
    if (last === undefined || items.length === 0) return top;
    items[0] = last;
    let i = 0;
    for (;;) {
      const left = 2 * i + 1;
      const right = left + 1;
      let first = i;
      if (left < items.length && this.less(items[left], items[first])) {
        first = left;
      }
      if (right < items.length && this.less(items[right], items[first])) {
        first = right;
      }
      if (first === i) return top;
      [items[i], items[first]] = [items[first], items[i]];
      i = first;
    }
  }
}

export function kthLargest(nums: number[], k: number): number {
  const heap = new MinHeap<number>((a, b) => a < b);
  for (const num of nums) {
    heap.push(num);
    if (heap.size > k) heap.pop();
  }
  const top = heap.peek();
  if (top === undefined) throw new Error("nums is empty");
  return top;
}
