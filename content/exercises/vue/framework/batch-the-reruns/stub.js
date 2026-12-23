const queue = new Set()
let pending = null

function queueJob(job) {
}

function nextTick() {
  return pending ?? Promise.resolve()
}
