`math.ceil(p / k)` goes through a float, which is exact at these sizes but loses precision once the numbers pass 2**53.
`-(-p // k)` and `(p + k - 1) // k` round up using integers only.
