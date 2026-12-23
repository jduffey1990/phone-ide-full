class Ticket {
  static next = 1

  constructor() {
    this.id = Ticket.next++
  }

  static reset() {
    Ticket.next = 1
  }
}
