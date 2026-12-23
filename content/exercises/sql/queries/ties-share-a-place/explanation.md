All three functions walk the rows in the window's `ORDER BY` order and hand out numbers.
They differ only when two rows are peers, meaning they compare equal on that order:

- `ROW_NUMBER` ignores ties and numbers every row: 5, 6, 7. Which of the two tied rows gets 5 is arbitrary unless you add a tie-breaker.
- `RANK` gives peers the same number, then skips: 5, 5, 7. It is "how many rows are ahead of me, plus one", like sports standings.
- `DENSE_RANK` gives peers the same number and does not skip: 5, 5, 6. It is "how many distinct values are ahead of me, plus one".

Map Set and Wool Socks both cost $18, so this data has exactly one tie, and it is where the three disagree.

Rule of thumb: `ROW_NUMBER` when you need exactly one row per slot, `RANK` for standings, `DENSE_RANK` for "the Nth highest value".
