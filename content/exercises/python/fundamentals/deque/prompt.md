Topic: keep only the last N items, evicting the oldest automatically

WHAT YOU ARE WRITING
--------------------
    last_n(items, n) -> list

    Return the last `n` items of `items`, in order. You MUST build it with a
    bounded deque rather than slicing, to drill the data structure.

THE PYTHONIC MOVE
-----------------
    A deque with maxlen is a fixed-size ring buffer: appending past the limit
    drops the oldest item from the other end automatically - O(1), no manual
    trimming:
        from collections import deque
        buf = deque(items, maxlen=n)   # feeding an iterable keeps only last n
        return list(buf)

    (Why a deque over a list? popleft()/append on a deque are O(1); doing
    list.pop(0) to evict the front is O(n).)

REQUIREMENTS
------------
    - Return a list of the last n items, oldest-to-newest.
    - n == 0 -> [].  n larger than len(items) -> all items.

EXAMPLE
-------
    last_n([1, 2, 3, 4, 5], 3) == [3, 4, 5]
    last_n([1, 2], 5) == [1, 2]
    last_n([1, 2, 3], 0) == []
