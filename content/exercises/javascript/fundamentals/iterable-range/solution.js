class Range {
  constructor(start, end) {
    this.start = start
    this.end = end
  }

  *[Symbol.iterator]() {
    for (let n = this.start; n < this.end; n++) yield n
  }
}
