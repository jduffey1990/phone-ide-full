class MinHeap:

    def __init__(self, less):
        self.items = []
        self.less = less

    def __len__(self) -> int:
        return len(self.items)

    def peek(self):
        return self.items[0] if self.items else None

    def push(self, item) -> None:
        items = self.items
        items.append(item)
        i = len(items) - 1
        while i > 0:
            parent = (i - 1) // 2
            if not self.less(items[i], items[parent]):
                break
            items[i], items[parent] = items[parent], items[i]
            i = parent

    def pop(self):
        items = self.items
        if not items:
            return None
        top = items[0]
        last = items.pop()
        if not items:
            return top
        items[0] = last
        i = 0
        while True:
            left = 2 * i + 1
            right = left + 1
            first = i
            if left < len(items) and self.less(items[left], items[first]):
                first = left
            if right < len(items) and self.less(items[right], items[first]):
                first = right
            if first == i:
                return top
            items[i], items[first] = items[first], items[i]
            i = first
