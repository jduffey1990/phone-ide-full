`tally(votes)` counts votes per candidate id and returns `[id, count]` pairs in the order each candidate first got a vote.

`tally(["30", "4", "30", "b7", "100"])` is `[["30", 2], ["4", 1], ["b7", 1], ["100", 1]]`.
