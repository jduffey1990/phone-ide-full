`makeDate`: new Date(Date.UTC(year, month - 1, day))
`daysInMonth`: new Date(Date.UTC(year, month, 0)).getUTCDate(): day 0 of next month is the last day of this one
