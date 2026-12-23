const DAYS = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]

function weekday(isoDate) {
  return DAYS[new Date(isoDate).getUTCDay()]
}
