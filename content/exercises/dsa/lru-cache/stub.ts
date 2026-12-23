export class LruCache<K, V> {
  private readonly capacity: number;
  private readonly items = new Map<K, V>();

  constructor(capacity: number) {
    this.capacity = capacity;
  }

  get(key: K): V | undefined {
    return this.items.get(key);
  }

  set(key: K, value: V): void {
    this.items.set(key, value);
  }

  get size(): number {
    return this.items.size;
  }
}
