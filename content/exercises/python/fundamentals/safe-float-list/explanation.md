float() raises ValueError for text like 'hello' and TypeError for None.
Catching both tells you the value could not be converted, without guessing which types are safe in advance.
EAFP means easier to ask forgiveness than permission.
