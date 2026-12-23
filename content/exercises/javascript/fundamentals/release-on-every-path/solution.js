function withLock(lock, work) {
  lock.acquire()
  try {
    return work()
  } finally {
    lock.release()
  }
}
