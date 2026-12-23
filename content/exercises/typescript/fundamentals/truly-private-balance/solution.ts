export class Account {
  #balance = 0

  deposit(amount: number) {
    this.#balance += amount
  }

  get total() {
    return this.#balance
  }
}
