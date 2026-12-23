export function createQueue() {
  return {
    run<T>(task: () => Promise<T>): Promise<T> {
      return task()
    },
  }
}
