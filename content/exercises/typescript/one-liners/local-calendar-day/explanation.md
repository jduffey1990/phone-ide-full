A `Date` stores one number: milliseconds since 1970-01-01T00:00:00Z.
There is no zone inside it.
`new Date(iso)` reads the offset in the string (`Z`, `-07:00`) to work out that number, and then the offset is gone.

The day only appears when you format, and `Intl.DateTimeFormat` with a `timeZone` option uses the IANA rules for that zone at that instant, daylight saving included.
At 02:00 UTC on July 1 it is 20:00 on June 30 in Denver and 11:00 on July 1 in Tokyo.
Slicing the ISO string reads the UTC day, which is right only for people in UTC.

`en-CA` happens to format a numeric short date as `YYYY-MM-DD`.
If you would rather not lean on a locale's pattern, `formatToParts` gives you the year, month and day as separate parts to assemble yourself.

Rule of thumb: store and pass instants, and pick a time zone only at the edge where a human reads the date.
`getDate()` and friends use the device's zone, which is why they make tests pass on one laptop and fail in CI.
