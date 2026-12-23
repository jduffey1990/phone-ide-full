function runInOrder(tasks) {
  return tasks.reduce(
    (chain, task) => chain.then((results) => task().then((result) => [...results, result])),
    Promise.resolve([]),
  )
}
