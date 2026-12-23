Given a string `s` made only of the characters `()[]{}`, return whether it is valid.

A string is valid when every opening bracket is closed by a bracket of the same kind, and brackets close in the reverse of the order they opened.
The empty string is valid.

```text
Input:  "()[]{}"
Output: true

Input:  "{[()]}"
Output: true

Input:  "([)]"
Output: false

Input:  "(()"
Output: false
```

The string can be 10,000 characters long.
