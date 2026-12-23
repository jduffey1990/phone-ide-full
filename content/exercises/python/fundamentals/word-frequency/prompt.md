Count word frequencies using `defaultdict(int)`.
`words` is a list of strings.
Return a dict mapping each word to its count.

```python
problem_1_word_frequency(['apple', 'banana', 'apple', 'cherry', 'banana', 'apple'])
# {'apple': 3, 'banana': 2, 'cherry': 1}
```

Hint: use `defaultdict(int)` so you can just do `counts[word] += 1`.
