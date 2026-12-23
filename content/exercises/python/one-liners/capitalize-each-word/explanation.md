`str.title()` uppercases any letter that follows a non-letter and lowercases every other letter.
The `'` in `it's` is a non-letter, so the `s` after it becomes `S`, and `USB` becomes `Usb`.
`capitalize()` per word fixes the apostrophe but still lowercases the rest of the word.

`w[:1].upper() + w[1:]` touches exactly one character.
The slice `w[:1]` is empty for an empty word, where `w[0]` would raise, and `split(" ")` produces empty words for runs of spaces.
Splitting on `" "` and joining on `" "` is an exact round trip, so the spacing comes back unchanged.

Rule of thumb: `title()` is fine for clean English words and wrong for names, acronyms and contractions.
