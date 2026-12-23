`//` floors, so `7 // -2` is `-4`.
`int(a / b)` divides as floats and then drops the fraction, which rounds toward zero.
`str.isdigit()` is `False` for `"-4"`, so it cannot tell numbers from operators here.
`round(a / b)` is no substitute: it goes to the nearest integer, so `round(7 / 4)` is `2` where the answer is `1`.
