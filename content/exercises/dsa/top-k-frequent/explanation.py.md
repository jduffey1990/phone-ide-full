`Counter(nums)` does the counting pass.
`heapq.nsmallest(k, counts, key=...)` iterates the keys of the counter and keeps the k with the smallest key in a heap of size k, so negating the count asks for the most frequent.
`Counter(nums).most_common(k)` does the same job and returns `(value, count)` pairs.
