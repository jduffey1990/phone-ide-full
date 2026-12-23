There are two collections here: the days that should exist and the days that do.
The days that should exist are not stored anywhere, so generate them: start at the first date and add one day at a time until the last date has been passed.
For each generated day the only question is "is there already a record for this date?".

Answering that by scanning the records costs a full pass per day.
Put every existing date string into a set once, and the question becomes a single constant-time lookup.
The total work is then the number of records plus the number of days in the range.

Do the day arithmetic on a real date value, not on the string.
Adding one day to a date type rolls 28 February into 1 March, or into 29 February in a leap year, without any calendar logic of your own.
Convert back to a `YYYY-MM-DD` string only to look it up in the set and to build the new record.

Start the result as a copy of the input list, so that adding to it leaves the caller's list alone, append a filler for each missing day, and sort once at the end.
Dates written as `YYYY-MM-DD` are fixed width with the biggest unit first, so sorting them as plain strings is sorting them by time.

Rule of thumb: to find what is missing from a known range, walk the range and look each item up in a set of what is present.
