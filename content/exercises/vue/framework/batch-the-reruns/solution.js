const queue = new Set()
let pending = null

function queueJob(job) {
  queue.add(job)
  if (!pending) pending = Promise.resolve().then(flush)
}

function flush() {
  for (const job of queue) {
    queue.delete(job)
    job()
  }
  pending = null
}

function nextTick() {
  return pending ?? Promise.resolve()
}
