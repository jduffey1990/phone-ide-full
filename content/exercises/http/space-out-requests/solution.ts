export class Spacer {
  interval: number;
  clock: () => number;
  sleep: (ms: number) => Promise<void>;
  nextSlot = -Infinity;

  constructor(
    perSecond: number,
    clock: () => number,
    sleep: (ms: number) => Promise<void>,
  ) {
    this.interval = 1000 / perSecond;
    this.clock = clock;
    this.sleep = sleep;
  }

  async wait(): Promise<void> {
    const now = this.clock();
    const slot = Math.max(now, this.nextSlot);
    this.nextSlot = slot + this.interval;
    if (slot > now) await this.sleep(slot - now);
  }
}

async function main() {
  const sleep = (ms: number) =>
    new Promise<void>((resolve) => setTimeout(resolve, ms));
  const spacer = new Spacer(2, () => performance.now(), sleep);
  const start = performance.now();

  async function one(todoId: number) {
    await spacer.wait();
    const res = await fetch(
      `https://jsonplaceholder.typicode.com/todos/${todoId}`,
    );
    const todo = await res.json();
    const seconds = ((performance.now() - start) / 1000).toFixed(1);
    console.log(`${seconds}s`, todo.title);
  }

  await Promise.all([1, 2, 3, 4].map(one));
}
