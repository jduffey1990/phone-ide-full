export function asPromise(read: (callback: (error: Error | null, value?: number) => void) => void): Promise<number> {
  return new Promise((resolve, reject) => read((error, value) => (error ? reject(error) : resolve(value!))));
}
