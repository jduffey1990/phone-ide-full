`"*" * n` builds a new string by repeating `"*"` n times, and any n at or below zero gives `""` instead of an error.
`card[-4:]` starts four from the end, and when the string is shorter than four, the start clamps to 0 and the slice is the whole string.
So for `"12"` the expression is `"" + "12"`.

Rule of thumb: before adding a length check, ask whether repetition and slicing already clamp the way you want.
