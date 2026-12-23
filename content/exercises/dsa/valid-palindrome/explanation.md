A palindrome is a claim about pairs: the first character matches the last, the second matches the second to last, and so on inward.
Two indices check exactly that, one starting at each end and stepping toward the other.
The first mismatch settles it as false, and if the indices meet without one, every pair matched.

The characters that do not count can be handled in two ways.
Build a cleaned, lowercased copy first and run the pointers over that, which is simple and costs O(n) extra space.
Or leave the string alone and have each pointer step past anything that is not a letter or digit before comparing, which needs no extra space.

Either way each character is looked at a constant number of times, so the time is O(n).

Be exact about what counts.
The underscore is neither a letter nor a digit, so `ab_a` reads as `aba`.
A digit and a letter never match, so `0P` is not a palindrome.

Rule of thumb: when a property pairs up positions from the two ends, walk two pointers inward and stop at the first pair that breaks it.
