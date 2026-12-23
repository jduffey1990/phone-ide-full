A character is stored as a number, and the letters of one case sit next to each other in the character table.
Subtract the code of the first letter of that case and a letter becomes a position from 0 to 25.
Add the shift, take the remainder after dividing by 26, add the first letter's code back, and the position is a letter again.
The remainder is what does the wrapping: position 25 plus 1 is 26, and 26 mod 26 is 0.

Each case has its own first letter, so pick the base by which range the character falls in.
A character in neither range has no position at all and is copied through untouched.
Check the two ranges explicitly: a general "is this a letter" test also says yes to accented letters, which have no place among the 26.

The trap is a negative shift.
Languages disagree on what the remainder of a negative number is.
Where it keeps the sign of the number being divided, position 0 shifted by -1 gives -1, and adding the base back lands on the character just before the alphabet.
Reducing the shift once, up front, to a value from 0 to 25 removes the question: a shift of -1 is the same cipher as a shift of 25, and from then on every sum is non-negative.

Reducing up front also means a shift of a billion costs nothing extra.
One pass over the string, O(n) time, building the output as a list of pieces joined once.

Rule of thumb: for anything that wraps around, convert to a zero-based position, do the arithmetic, take the remainder, and make sure the value going into the remainder cannot be negative.
