function daysInMonth(year, month) {
  return new Date(Date.UTC(year, month, 0)).getUTCDate()
}
