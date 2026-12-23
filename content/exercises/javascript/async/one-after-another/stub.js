function runInOrder(tasks) {
  return Promise.all(tasks.map((task) => task()))
}
