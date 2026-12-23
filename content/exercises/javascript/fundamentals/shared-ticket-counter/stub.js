class Ticket {
  next = 1

  constructor() {
    this.id = this.next++
  }

  static reset() {}
}
