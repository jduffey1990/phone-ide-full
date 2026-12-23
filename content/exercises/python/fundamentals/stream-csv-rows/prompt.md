Write a generator that reads a large CSV line by line and yields each row as a dict keyed by the header row.
Don't load the whole file.

The argument is an open file, or anything that gives lines when iterated, such as `io.StringIO(text)`.
