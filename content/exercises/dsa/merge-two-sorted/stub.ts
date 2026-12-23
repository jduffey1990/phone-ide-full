export class ListNode {
  val: number;
  next: ListNode | null;

  constructor(val = 0, next: ListNode | null = null) {
    this.val = val;
    this.next = next;
  }
}

export function merge(a: ListNode | null, b: ListNode | null): ListNode | null {
  throw new Error("TODO");
}
