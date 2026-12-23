Two `Map` objects are never `===` just because their contents match, so there is no one-line comparison.
A single map does the job: add one for each character of the first string, subtract one for each character of the second, and fail as soon as a count would go below zero.
