export class CircuitOpen extends Error {}

export class Breaker {
  threshold: number;
  cooldown: number;
  clock: () => number;
  failures = 0;
  openedAt: number | null = null;

  constructor(threshold: number, cooldown: number, clock: () => number) {
    this.threshold = threshold;
    this.cooldown = cooldown;
    this.clock = clock;
  }

  async call<T>(fn: () => Promise<T>): Promise<T> {
    if (
      this.openedAt !== null &&
      this.clock() - this.openedAt < this.cooldown
    ) {
      throw new CircuitOpen("failing fast");
    }
    let result: T;
    try {
      result = await fn();
    } catch (err) {
      this.failures++;
      if (this.openedAt !== null || this.failures >= this.threshold) {
        this.openedAt = this.clock();
      }
      throw err;
    }
    this.failures = 0;
    this.openedAt = null;
    return result;
  }
}

async function main() {
  const breaker = new Breaker(2, 30, () => performance.now() / 1000);
  const getTodo = async () => {
    const res = await fetch("https://jsonplaceholder.typicode.com/todos/0");
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return res.json();
  };
  for (let i = 0; i < 4; i++) {
    try {
      await breaker.call(getTodo);
    } catch (err) {
      console.log(err instanceof CircuitOpen ? "CircuitOpen" : String(err));
    }
  }
}
