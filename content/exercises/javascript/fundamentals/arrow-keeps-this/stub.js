class Ticker {
  constructor() {
    this.count = 0
  }

  start(schedule) {
    schedule(function () {
      this.count++
    })
  }
}
