export async function errorMessage(action: () => Promise<unknown>): Promise<string> {
  throw new Error("TODO")
}
