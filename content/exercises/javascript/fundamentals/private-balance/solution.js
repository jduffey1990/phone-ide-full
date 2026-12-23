class Account {
  #balance = 0

  deposit(n) {
    this.#balance += n
  }

  withdraw(n) {
    if (n > this.#balance) throw new Error("insufficient funds")
    this.#balance -= n
  }

  get balance() {
    return this.#balance
  }
}
