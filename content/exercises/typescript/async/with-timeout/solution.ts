export function withTimeout(task: Promise<string>, ms: number): Promise<string> {
  return Promise.race([task, new Promise<string>((resolve) => setTimeout(() => resolve("timeout"), ms))]);
}
