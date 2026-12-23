Talking points:
- "deque(items, maxlen=n) keeps only the last n as it ingests - appending past
  maxlen drops the oldest from the front automatically, O(1) each."
- "Over a list you'd do list.pop(0) to evict the front, which is O(n); deque is
  the right structure for FIFO/ring-buffer access at both ends."
