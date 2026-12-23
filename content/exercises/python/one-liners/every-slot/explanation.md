`[e for a in A for b in B]` is compiled as `for a in A:` with `for b in B:` nested inside it, appending `e` in the innermost body.
So the leftmost clause changes slowest.
Writing the clauses as `for hour in hours for day in days` produces hour-major order: `Mon 9:00, Tue 9:00, ...`.

Rule of thumb: read the clauses top to bottom as if they were indented loops.
