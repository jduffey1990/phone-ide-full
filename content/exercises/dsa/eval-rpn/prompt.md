Given a list of strings `tokens` holding an arithmetic expression in reverse Polish notation, return its value as an integer.

In this notation an operator comes after its two operands, so `"2", "1", "+"` means 2 + 1.
Each token is an integer (possibly negative) or one of `+`, `-`, `*`, `/`.
Division drops the fractional part, rounding toward zero: 7 / -2 is -3.
The expression is always valid, and no division is by zero.

```text
Input:  ["2", "1", "+", "3", "*"]
Output: 9

Input:  ["4", "13", "5", "/", "+"]
Output: 6

Input:  ["7", "-2", "/"]
Output: -3
```
