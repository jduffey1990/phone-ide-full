Talking points:
- "defaultdict(float) gives every missing key a 0.0 the first time I touch
  it, so `final[status] += total` needs no `if status in final` guard."
- "One pass, O(n). I return the defaultdict directly; it compares equal to a
  plain dict with the same contents, so callers can't tell the difference."
