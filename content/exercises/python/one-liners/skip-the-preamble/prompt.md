A config file starts with comment lines beginning with `#`.
Return everything from the first non-comment line on, including any later comment lines.

`['# a', '# b', 'x=1', '# keep', 'y=2']` becomes `['x=1', '# keep', 'y=2']`.

One line.
