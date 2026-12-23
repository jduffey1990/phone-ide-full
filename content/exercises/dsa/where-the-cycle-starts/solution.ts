export class ListNode {
  val: number;
  next: ListNode | null;

  constructor(val = 0, next: ListNode | null = null) {
    this.val = val;
    this.next = next;
  }
}

export function cycleStart(head: ListNode | null): ListNode | null {
  let slow = head;
  let fast = head;
  while (slow && fast && fast.next) {
    slow = slow.next;
    fast = fast.next.next;
    if (slow === fast) {
      let seeker = head;
      while (seeker && slow && seeker !== slow) {
        seeker = seeker.next;
        slow = slow.next;
      }
      return seeker;
    }
  }
  return null;
}
