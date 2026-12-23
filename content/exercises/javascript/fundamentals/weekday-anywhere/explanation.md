The spec has two rules for ISO strings.
A date-only form like `"2024-03-10"` is read as midnight UTC.
A date-time form without an offset, like `"2024-03-10T00:00"`, is read as local time.

A Date holds nothing but a count of milliseconds since 1970-01-01 UTC; it stores no time zone.
`getDay()` converts that instant to the device's zone first: in Denver (UTC-7), midnight UTC on Sunday is 5 pm on Saturday, so the local getter says Saturday.
`getUTCDay()` reads the same instant in UTC, matching how it was parsed.
(East of UTC the local version happens to work, which is how this bug ships.)

Rule of thumb: pair the parse with the getters, UTC in and UTC out.
A calendar date with no time is not an instant: keep it as the string, or a Postgres `date`, not a timestamp.
