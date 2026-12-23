export function failing(message: string): Promise<never> {
  return Promise.reject(new Error(message));
}
