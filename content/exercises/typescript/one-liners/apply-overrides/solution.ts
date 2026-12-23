export function applyOverrides(config: Record<string, unknown>, overrides: Record<string, unknown>): void {
  Object.assign(config, overrides);
}
