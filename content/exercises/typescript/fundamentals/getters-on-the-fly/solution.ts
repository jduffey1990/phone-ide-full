export class Temperature {
  celsius: number

  constructor(celsius: number) {
    this.celsius = celsius
  }

  get fahrenheit(): number {
    return (this.celsius * 9) / 5 + 32
  }

  set fahrenheit(f: number) {
    this.celsius = ((f - 32) * 5) / 9
  }
}
