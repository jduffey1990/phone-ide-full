class Temperature {
  constructor(celsius) {
    this.celsius = celsius
  }

  get fahrenheit() {
    return (this.celsius * 9) / 5 + 32
  }

  set fahrenheit(f) {
    this.celsius = ((f - 32) * 5) / 9
  }
}
