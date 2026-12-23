`typeof null` is `"object"`, so a check for an object has to rule out `null` separately.
A missing property reads as `undefined` without any error, which is why a bad payload travels so far before something breaks.
