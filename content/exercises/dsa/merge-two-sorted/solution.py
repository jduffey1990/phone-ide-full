class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def merge(a: ListNode | None, b: ListNode | None) -> ListNode | None:
    front = ListNode()
    tail = front
    while a and b:
        if a.val <= b.val:
            tail.next, a = a, a.next
        else:
            tail.next, b = b, b.next
        tail = tail.next
    tail.next = a or b
    return front.next
