`new Date("2022-02-04")` parses a date-only string as midnight UTC, not local time.
So stay in UTC for the whole walk: step with `setUTCDate(d.getUTCDate() + 1)` and read the date back with `toISOString().slice(0, 10)`.
Mixing in the local methods (`getDate`, `setDate`) gives the previous day in any timezone behind UTC.

`setUTCDate` past the end of a month rolls over into the next one.

`sort` with no comparator would turn each record into the string `"[object Object]"`, so pass one that compares the `date` fields.
