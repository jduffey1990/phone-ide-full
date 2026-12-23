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
        return self.items.pop(0) if self.items else None
