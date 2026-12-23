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
  private cap: number;
  private map: Map<number, DNode>;
  private head: DNode;
  private tail: DNode;
  constructor(capacity: number) {
    this.cap = capacity;
    this.head = new DNode();
    this.tail = new DNode();
    this.head.next = this.tail;
    this.tail.prev = this.head;
    this.map = new Map();
  }

  get(key: number): number {
    if (this.map.has(key)) {
      const node: DNode = this.map.get(key)!;
      this.chopNode(node);
      this.moveToMRU(node);
      return node.value;
    }
    return -1;
  }

  put(key: number, value: number): void {
    if (this.map.has(key)) {
      const node: DNode = this.map.get(key)!;
      node.value = value;
      this.chopNode(node);
      this.moveToMRU(node);
    } else {
      if (this.map.size === this.cap) {
        this.deleteLRU();
      }
      const newNode = new DNode(key, value);
      this.map.set(key, newNode);
      this.moveToMRU(newNode);
    }
  }

  moveToMRU(node: DNode): void {
    const current: DNode = this.tail.prev;
    node.next = this.tail;
    node.prev = current;
    current.next = node;
    this.tail.prev = node;
  }

  deleteLRU(): void {
    if (this.cap === 0) {
      return;
    }
    const LRU: DNode = this.head.next;
    const nextUp: DNode = LRU.next;
    this.head.next = nextUp;
    nextUp.prev = this.head;
    this.map.delete(LRU.key);
  }

  chopNode(node: DNode): void {
    const next: DNode = node.next;
    const prev: DNode = node.prev;
    next.prev = prev;
    prev.next = next;
  }
}
