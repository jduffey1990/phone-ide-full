A recursive answer is three lines, but the call stack gives out at roughly ten thousand frames, and a tree can be one long chain.
The solution here counts levels instead: hold the current level as an array, build the next one from its children, and add one each round.
