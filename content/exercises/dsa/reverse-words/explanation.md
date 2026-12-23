Reversing a list of words and joining them with one space is the easy half.
The part that decides whether the answer is right is how the string gets cut into words.

Cutting at every single space treats two spaces in a row as having an empty word between them, and a leading space as having an empty word in front of it.
Those empty strings survive the reverse and the join, so they come back as doubled spaces and as a space on the end.
`"  hello world  "` cut that way is five or six pieces, only two of which are words.

So the cut has to treat a whole run of spaces as one separator, or the empty pieces have to be thrown away before joining.
Either way the list holds only real words, and an empty or all-space string yields an empty list, which joins to an empty string with no special case.

One pass to split, one to join: O(n) time and O(n) extra space.

Rule of thumb: when input may have repeated or stray separators, decide what happens to the empty pieces before doing anything else with the split.
