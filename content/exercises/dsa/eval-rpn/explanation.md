Postfix order means that by the time an operator arrives, its operands have already been read, and they are the two most recent values not yet used.
"Most recent, not yet used" is a stack.

Push every number.
On an operator, pop two values, apply it, and push the result back, where it becomes an operand for whatever comes next.
A valid expression leaves exactly one value on the stack: the answer.

The order of the two pops is the whole trap.
The value on top was pushed last, so it is the right-hand operand; the one under it is the left.
Addition and multiplication hide the mistake, and `"5", "3", "-"` exposes it: the answer is 2, not -2.

Two smaller things.
A token like `-4` is a number, so test for the four operator strings and treat everything else as a number, instead of looking at the first character.
Division rounds toward zero, which differs from flooring only when the result is negative: 7 / -2 is -3, where flooring gives -4.

One pass, O(n) time, and the stack holds at most about half the tokens.
