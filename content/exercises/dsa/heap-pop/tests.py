def less_num(a, b):
    return a < b


def filled(values, less=less_num):
    heap = MinHeap(less)
    for value in values:
        heap.push(value)
    return heap


def drain(heap):
    out = []
    while len(heap) > 0:
        out.append(heap.pop())
    return out


def test_smallest_first():
    """Pops come out smallest first"""
    assert drain(filled([5, 3, 8, 1])) == [1, 3, 5, 8]


def test_smaller_child():
    """The new root sinks toward its smaller child"""
    assert drain(filled([1, 5, 2, 9])) == [1, 2, 5, 9]


def test_longer_list():
    """Eleven items with a repeat come out sorted"""
    assert drain(filled([9, 4, 7, 1, 8, 2, 6, 3, 5, 0, 4])) == [0, 1, 2, 3, 4, 4, 5, 6, 7, 8, 9]


def test_interleaved():
    """Pops and pushes can interleave"""
    heap = filled([6, 2, 9])
    first = heap.pop()
    heap.push(1)
    heap.push(7)
    assert [first] + drain(heap) == [2, 1, 6, 7, 9]


def test_only_item():
    """Popping the only item empties the heap"""
    heap = filled([42])
    assert [heap.pop(), len(heap), heap.pop()] == [42, 0, None]


def test_empty():
    """Popping an empty heap returns nothing and keeps it empty"""
    heap = filled([])
    assert [heap.pop(), len(heap)] == [None, 0]


def test_comparison_decides():
    """The comparison decides the order: highest priority first"""
    tasks = [("low", 1), ("urgent", 9), ("mid", 5), ("high", 7)]
    heap = filled(tasks, lambda a, b: a[1] > b[1])
    assert [name for name, _ in drain(heap)] == ["urgent", "high", "mid", "low"]
