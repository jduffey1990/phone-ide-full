The Date API copied Java 1.0's design: months run 0 to 11, days 1 to 31.
`Date.UTC(year, month, day)` does not validate its fields; it turns them into a count of milliseconds, so out-of-range values carry over into the next field.

Passing the 1-based month where a 0-based one is expected means "the next month", and day `0` means "the day before the 1st".
Together they land on the last day of the month you meant, and `getUTCDate()` reads its number.
Leap years (every 4th, except centuries, except every 400th) come for free.

The UTC functions never touch the local time zone.
The local ones (`new Date(y, m, d)`, `getDate()`) can shift across a daylight-saving change or midnight.

Rule of thumb: do calendar math in UTC and convert to local time only for display.
`Temporal`, as it reaches every engine, fixes all of this with real calendar types.
