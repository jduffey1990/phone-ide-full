class Money {
  constructor(cents) {
    this.cents = cents
  }

  toString() {
    const whole = this.cents / 100n
    const part = (this.cents % 100n).toString().padStart(2, "0")
    return `${whole}.${part}`
  }

  toJSON() {
    return this.toString()
  }
}
