`csv.DictReader` is itself an iterator that pulls one line from the file each time it is asked for a row.
A generator that yields from it keeps exactly one row in memory, however large the file is.
It also handles quoted commas, which a plain `line.split(',')` would break.
