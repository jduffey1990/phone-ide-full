class DNode {
  key: number;
  value: number;
  prev: DNode;
  next: DNode;
  constructor(key = 0, value = 0) {
    this.key = key;
    this.value = value;
  }
}

class LRUCache {
  constructor(capacity: number) {
    throw new Error("TODO");
  }

  get(key: number): number {
    throw new Error("TODO");
  }

  put(key: number, value: number): void {
    throw new Error("TODO");
  }
}
