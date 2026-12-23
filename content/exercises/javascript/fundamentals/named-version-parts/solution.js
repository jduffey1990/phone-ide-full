const VERSION = /^v?(?<major>\d+)\.(?<minor>\d+)\.(?<patch>\d+)/

function parseVersion(text) {
  const groups = text.match(VERSION)?.groups
  if (!groups) return null
  return { major: Number(groups.major), minor: Number(groups.minor), patch: Number(groups.patch) }
}
