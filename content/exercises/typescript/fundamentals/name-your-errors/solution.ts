export class NotFoundError extends Error {
  override name = "NotFoundError"
  readonly status = 404

  constructor(what: string) {
    super(`${what} not found`)
  }
}
