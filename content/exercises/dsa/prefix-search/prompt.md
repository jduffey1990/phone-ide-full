Build a word store with two operations, named in the stub:

- add a word (adding it twice keeps one copy)
- given a prefix, return every stored word that starts with it, in alphabetical order

```text
Input:  add "car", "cart", "care", "cat", then look up "car"
Output: ["car", "care", "cart"]

Input:  add "cart", then look up "car"
Output: ["cart"]

Input:  add "car", then look up "dog"
Output: []
```

A lookup should only walk the letters of the prefix and the words under it, not every stored word.
