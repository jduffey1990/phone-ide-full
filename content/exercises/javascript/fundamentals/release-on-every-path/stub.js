function withLock(lock, work) {
  lock.acquire()
  const result = work()
  lock.release()
  return result
}
